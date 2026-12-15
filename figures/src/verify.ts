import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadH7Replay, loadOptimizationAB, loadS4Summary, loadSummary, loadSystemFacts } from './data.js';
import { THEME } from './theme.js';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FIGURES_ROOT = path.resolve(HERE, '..');
const SVG_DIR = path.join(FIGURES_ROOT, 'svg');
const PNG_DIR = path.join(FIGURES_ROOT, 'png');

function readPngDimensions(pngPath: string): { width: number; height: number } {
  const buf = fs.readFileSync(pngPath);
  const sig = buf.subarray(0, 8);
  assert.equal(sig.toString('hex'), '89504e470d0a1a0a', `${pngPath} invalid PNG signature`);
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  return { width, height };
}

function main() {
  const summary = loadSummary();
  const facts = loadSystemFacts() as unknown as Record<string, unknown>;
  const optRows = loadOptimizationAB();
  const s4Summary = loadS4Summary();
  const h7Replay = loadH7Replay();

  const lookup = new Map<string, number>();
  for (const row of summary) {
    for (const field of ['pp_mean', 'tg_mean', 'vram_used_mean', 'vram_free_mean', 'wall_mean'] as const) {
      const val = row[field];
      if (typeof val === 'number') {
        lookup.set(`${row.config}.${field}`, val);
      }
    }
  }
  for (const row of optRows) {
    for (const field of ['load_s', 't1_tg_tok_s', 't2_tg_tok_s', 'commit_used_gb', 'vram_free_mib', 'moe_uploaded_small_mib'] as const) {
      const val = row[field];
      if (typeof val === 'number') {
        lookup.set(`opt.${row.config}.${field}`, val);
      }
    }
  }
  for (const row of s4Summary) {
    for (const field of [
      'warm_tg_mean', 'warm_pp_mean', 'cold_tg_mean', 'cold_pp_mean',
      'long_ctx_tg_mean', 'hit_rate_mean', 'power_mean_w', 'gpu_j_per_tok_mean',
      'rxpci_mean_mbs', 'txpci_mean_mbs', 'typeperf_shr_mean',
    ] as const) {
      const val = row[field];
      if (typeof val === 'number') {
        lookup.set(`s4.${row.config}.${field}`, val);
      }
    }
  }
  for (const row of h7Replay) {
    lookup.set(`h7.${row.cache_mib}.replay_skip0_hit_pct`, row.replay_skip0_hit_pct);
    lookup.set(`h7.${row.cache_mib}.replay_skip256_hit_pct`, row.replay_skip256_hit_pct);
    if (typeof row.live_h3_hit_pct === 'number') {
      lookup.set(`h7.${row.cache_mib}.live_h3_hit_pct`, row.live_h3_hit_pct);
    }
  }
  for (const [k, v] of Object.entries(facts)) {
    if (typeof v === 'number') {
      lookup.set(`facts.${k}`, v);
    }
  }

  const expectedFiles: [string, number, number][] = [
    ['f1-hardware', THEME.width, THEME.height],
    ['f2-runtime-method', THEME.width, THEME.height],
    ['f3-decode-throughput', THEME.width, THEME.height],
    ['f4-ncmoe-sweep', THEME.width, THEME.height],
    ['f5-cache-sweep', THEME.width, THEME.height],
    ['f6-vram-headroom', THEME.width, THEME.height],
    ['f7-context-and-cold-warm', THEME.width, THEME.height],
    ['f8-before-after-optimization', THEME.width, THEME.height],
    ['f9-cache-saturation-and-replay', THEME.width, THEME.height],
    ['f10-context-share-power-pcie', THEME.width, THEME.height],
    ['social-preview', THEME.socialWidth, THEME.socialHeight],
  ];

  let checkedPoints = 0;

  for (const [name, expW, expH] of expectedFiles) {
    const pngPath = path.join(PNG_DIR, `${name}.png`);
    const svgPath = path.join(SVG_DIR, `${name}.svg`);
    assert.equal(fs.existsSync(pngPath), true, `Missing ${pngPath}`);
    assert.equal(fs.existsSync(svgPath), true, `Missing ${svgPath}`);

    const dims = readPngDimensions(pngPath);
    assert.equal(dims.width, expW, `${name}.png width ${dims.width} != ${expW}`);
    assert.equal(dims.height, expH, `${name}.png height ${dims.height} != ${expH}`);

    const svg = fs.readFileSync(svgPath, 'utf8');

    // Enforce minimum font size 14px everywhere
    for (const m of svg.matchAll(/font-size="([0-9.]+)"/g)) {
      const sz = Number(m[1]);
      assert.ok(sz >= 14, `${name}.svg has font-size ${sz} < 14`);
    }

    // Enforce Figure title <= 80 chars on main figures
    if (name !== 'social-preview') {
      const titleMatch = svg.match(/<text[^>]*font-size="26"[^>]*>([^<]+)<\/text>/);
      assert.ok(titleMatch, `${name}.svg missing title`);
      assert.ok(titleMatch[1].length <= 80, `${name}.svg title too long: ${titleMatch[1].length}`);
    }

    // Enforce alert color #B42318 strictly limited to cliff / WDDM spill annotations (F4 and F9)
    if (name !== 'f4-ncmoe-sweep' && name !== 'f9-cache-saturation-and-replay') {
      assert.equal(svg.includes(THEME.colors.alert), false, `${name}.svg uses alert red outside F4/F9`);
    }

    // Check every plotted data-verify-key value against summary.csv / system_facts.json (tolerance 0.01)
    for (const m of svg.matchAll(/data-verify-key="([^"]+)"[^>]*data-verify-val="([^"]+)"/g)) {
      const key = m[1];
      const plotted = Number(m[2]);
      assert.ok(lookup.has(key), `${name}.svg references unknown verify key ${key}`);
      const expected = lookup.get(key)!;
      const diff = Math.abs(plotted - expected);
      assert.ok(diff <= 0.01, `${name}.svg value mismatch on ${key}: plotted=${plotted}, expected=${expected}`);
      checkedPoints += 1;
    }
  }

  console.log(`VERIFIED ${expectedFiles.length} PNG+SVG pairs and ${checkedPoints} plotted CSV/fact values (tol <= 0.01).`);
}

main();
