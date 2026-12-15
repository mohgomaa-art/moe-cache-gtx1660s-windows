"""Repository hygiene, scrubbing, banned-word, relative link, and .gitignore checks."""
from __future__ import annotations

import pathlib
import re

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent

BANNED_WORDS = [
    "revolutionary",
    "breakthrough",
    "game-changing",
    "unprecedented",
    "blazing",
    "supercharge",
    "unlock",
    "world's first",
    "ultimate",
]

SECRET_AND_PII_PATTERNS = [
    ("windows_user_path", re.compile(r"C:\\Users\\(?!(?:REDACTED|<))[^\\\s\"'`]+", re.I)),
    ("windows_username_literal", re.compile(r"\bmnile\b", re.I)),
    ("host_unc_share", re.compile(r"\\\\MG\\", re.I)),
    ("github_token", re.compile(r"\bgh[opusr]_[A-Za-z0-9]{20,}\b")),
    ("hf_token", re.compile(r"\bhf_[A-Za-z0-9]{20,}\b")),
    ("private_key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("email_address", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    (
        "non_loopback_ipv4",
        re.compile(
            r"\b(?!127\.0\.0\.1\b)(?!0\.0\.0\.0\b)(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\."
            r"(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\."
            r"(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\."
            r"(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\b"
        ),
    ),
]

EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\u2600-\u27BF\u2705\u274C\u26A0\u2139]", flags=re.UNICODE
)


def _iter_repo_text_files() -> list[pathlib.Path]:
    skip_dirs = {"node_modules", ".git", ".pytest_cache", "__pycache__", "fonts", "png"}
    out: list[pathlib.Path] = []
    for p in REPO_ROOT.rglob("*"):
        if not p.is_file():
            continue
        if any(part in skip_dirs for part in p.parts):
            continue
        if p.suffix.lower() in {".png", ".ttf", ".woff2"}:
            continue
        out.append(p)
    return sorted(out)


def test_no_pii_secrets_or_non_loopback_ips() -> None:
    hits: list[str] = []
    llama_ts_prefix = re.compile(r"^\d+\.\d{2}\.\d{3}\.\d{3}(?=\s+[IWE]\s)")
    for p in _iter_repo_text_files():
        rel = p.relative_to(REPO_ROOT).as_posix()
        if rel == "tests/test_repo_integrity.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(txt.splitlines(), start=1):
            scrubbed_ts = llama_ts_prefix.sub("<TS>", line)
            for label, rx in SECRET_AND_PII_PATTERNS:
                for m in rx.finditer(scrubbed_ts):
                    hits.append(f"{rel}:{lineno}: [{label}] {m.group(0)}")
    assert not hits, "PII/Secret hits found:\n" + "\n".join(hits)


def test_generated_markdown_blocks_are_in_sync() -> None:
    import sys
    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import generate_docs_tables as gdt  # noqa: E402

    expected = gdt.build_blocks()
    files = [
        REPO_ROOT / "README.md",
        REPO_ROOT / "report" / "research-report.md",
        REPO_ROOT / "report" / "results.md",
        REPO_ROOT / "report" / "limitations.md",
        REPO_ROOT / "docs" / "hardware.md",
        REPO_ROOT / "docs" / "hr-kfs-audit.md",
        REPO_ROOT / "docs" / "before-after-optimization.md",
        REPO_ROOT / "docs" / "session4-closure.md",
    ]
    for path in files:
        txt = path.read_text(encoding="utf-8")
        for key, block in expected.items():
            pattern = re.compile(
                rf"<!-- BEGIN GENERATED: {re.escape(key)} -->\r?\n([\s\S]*?)\r?\n<!-- END GENERATED: {re.escape(key)} -->"
            )
            m = pattern.search(txt)
            if m:
                assert m.group(1) == block, f"Generated block {key} in {path.name} out of sync"


def test_no_banned_words_or_emojis_in_docs_or_figures() -> None:
    hits: list[str] = []
    for p in _iter_repo_text_files():
        rel = p.relative_to(REPO_ROOT).as_posix()
        if rel == "tests/test_repo_integrity.py":
            continue
        if p.suffix.lower() not in {".md", ".tsx", ".ts"} and not rel.startswith("docs/"):
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        low = txt.lower()
        for w in BANNED_WORDS:
            if w in low:
                hits.append(f"{rel}: banned word '{w}'")
        if EMOJI_RE.search(txt):
            hits.append(f"{rel}: contains emoji")
    assert not hits, "Style violations:\n" + "\n".join(hits)


def test_relative_markdown_links_resolve() -> None:
    broken: list[str] = []
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    md_files = [
        REPO_ROOT / "README.md",
        REPO_ROOT / "ATTRIBUTION.md",
        *(REPO_ROOT / "report").glob("*.md"),
        *(REPO_ROOT / "docs").glob("*.md"),
    ]
    for mf in md_files:
        txt = mf.read_text(encoding="utf-8")
        for m in link_re.finditer(txt):
            target = m.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (mf.parent / target).resolve()
            if not resolved.exists():
                broken.append(f"{mf.relative_to(REPO_ROOT)}: broken link -> {target}")
    assert not broken, "Broken relative links:\n" + "\n".join(broken)


def test_gitignore_required_entries() -> None:
    gi = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
    for req in ["models/", "*.gguf", "node_modules/", "venv/", ".venv/"]:
        assert req in gi, f"Missing .gitignore rule: {req}"
