import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
export const REPO_ROOT = path.resolve(HERE, '..', '..');
export const PROCESSED_DIR = path.join(REPO_ROOT, 'benchmarks', 'processed');

export interface SummaryRow {
  config: string;
  source: 'bench' | 'server';
  session: 'session_1_exploratory' | 'session_2_controlled';
  context: number;
  cache_mib: number;
  cold_or_warm: 'cold' | 'warm' | 'mixed';
  n: number;
  reported_repeats: number;
  pp_mean: number | null;
  pp_sd: number | null;
  tg_mean: number | null;
  tg_sd: number | null;
  vram_used_mean: number | null;
  vram_free_mean: number | null;
  shared_gpu_mean: number | null;
  pagefile_delta_mean: number | null;
  wall_mean: number | null;
  temp_mean: number | null;
}

export interface PromptRow {
  config: string;
  run: number;
  prompt_index: number;
  task_id: number;
  cache_n: number | null;
  prompt_tokens: number;
  prompt_ms: number;
  pp_tok_s: number;
  eval_tokens: number;
  eval_ms: number;
  tg_tok_s: number;
  cold_or_warm: string;
}

export interface SystemFacts {
  cpu: string;
  cpu_cores: number;
  cpu_threads: number;
  cpu_isa: string[];
  motherboard: string;
  ram_gb_nominal: number;
  ram_gb_usable: number;
  ram_config: string;
  ram_module: string;
  gpu: string;
  gpu_arch: string;
  vram_total_mib: number;
  vram_cuda_mib: number;
  pcie_link: string;
  nvidia_driver: string;
  os: string;
  llama_cpp_build: string;
  llama_cpp_commit: string;
  cuda_runtime: string;
  model_name: string;
  model_bytes: number;
  model_sha256: string;
  model_layers: number;
  model_params_b: number;
  model_active_b: number;
  ssd_drive: string;
  pinned_mib: number;
  mmap_total_mib: number;
  m1d_ncmoe28_shared_mib: number;
  m1d_ncmoe26_shared_mib: number;
  cliff_cause_label: string;
}

function parseCsvRecords(filePath: string): Record<string, string>[] {
  const raw = fs.readFileSync(filePath, 'utf8').trim();
  const lines = raw.split(/\r?\n/);
  const headers = lines[0].split(',');
  return lines.slice(1).filter(Boolean).map((line) => {
    const cols = line.split(',');
    const rec: Record<string, string> = {};
    headers.forEach((h, i) => {
      rec[h] = cols[i] ?? '';
    });
    return rec;
  });
}

function numOrNull(v: string): number | null {
  if (v === '' || v === undefined) return null;
  const parsed = Number(v);
  return Number.isFinite(parsed) ? parsed : null;
}

export function loadSummary(): SummaryRow[] {
  const records = parseCsvRecords(path.join(PROCESSED_DIR, 'summary.csv'));
  return records.map((r) => ({
    config: r.config,
    source: r.source as 'bench' | 'server',
    session: r.session as 'session_1_exploratory' | 'session_2_controlled',
    context: Number(r.context),
    cache_mib: Number(r.cache_mib),
    cold_or_warm: r.cold_or_warm as 'cold' | 'warm' | 'mixed',
    n: Number(r.n),
    reported_repeats: Number(r.reported_repeats),
    pp_mean: numOrNull(r.pp_mean),
    pp_sd: numOrNull(r.pp_sd),
    tg_mean: numOrNull(r.tg_mean),
    tg_sd: numOrNull(r.tg_sd),
    vram_used_mean: numOrNull(r.vram_used_mean),
    vram_free_mean: numOrNull(r.vram_free_mean),
    shared_gpu_mean: numOrNull(r.shared_gpu_mean),
    pagefile_delta_mean: numOrNull(r.pagefile_delta_mean),
    wall_mean: numOrNull(r.wall_mean),
    temp_mean: numOrNull(r.temp_mean),
  }));
}

export interface RunRow {
  config: string;
  source: 'bench' | 'server';
  context: number;
  cache_mib: number;
  run: number;
  pp_tok_s: number | null;
  tg_tok_s: number | null;
  vram_used_mib: number | null;
  vram_free_mib: number | null;
  shared_gpu_mib: number | null;
  pagefile_delta_mb: number | null;
  wall_s: number | null;
  temp_c: number | null;
  cold_or_warm: string;
}

export function loadRuns(): RunRow[] {
  const records = parseCsvRecords(path.join(PROCESSED_DIR, 'runs.csv'));
  return records.map((r) => ({
    config: r.config,
    source: r.source as 'bench' | 'server',
    context: Number(r.context),
    cache_mib: Number(r.cache_mib),
    run: Number(r.run),
    pp_tok_s: numOrNull(r.pp_tok_s),
    tg_tok_s: numOrNull(r.tg_tok_s),
    vram_used_mib: numOrNull(r.vram_used_mib),
    vram_free_mib: numOrNull(r.vram_free_mib),
    shared_gpu_mib: numOrNull(r.shared_gpu_mib),
    pagefile_delta_mb: numOrNull(r.pagefile_delta_mb),
    wall_s: numOrNull(r.wall_s),
    temp_c: numOrNull(r.temp_c),
    cold_or_warm: r.cold_or_warm,
  }));
}

export function loadPrompts(): PromptRow[] {
  const records = parseCsvRecords(path.join(PROCESSED_DIR, 'prompts.csv'));
  return records.map((r) => ({
    config: r.config,
    run: Number(r.run),
    prompt_index: Number(r.prompt_index),
    task_id: Number(r.task_id),
    cache_n: numOrNull(r.cache_n),
    prompt_tokens: Number(r.prompt_tokens),
    prompt_ms: Number(r.prompt_ms),
    pp_tok_s: Number(r.pp_tok_s),
    eval_tokens: Number(r.eval_tokens),
    eval_ms: Number(r.eval_ms),
    tg_tok_s: Number(r.tg_tok_s),
    cold_or_warm: r.cold_or_warm,
  }));
}

export function loadSystemFacts(): SystemFacts {
  return JSON.parse(fs.readFileSync(path.join(PROCESSED_DIR, 'system_facts.json'), 'utf8')) as SystemFacts;
}

export interface OptRow {
  config: string;
  group: string;
  phase_label: string;
  context: number;
  kv_type: string;
  cache_mib: number;
  cpu_share: number;
  load_mode: string;
  direct_io_env: string;
  direct_io_active: string;
  batch_ubatch: string;
  threads_tb: string;
  load_s: number | null;
  t1_pp_tok_s: number | null;
  t1_tg_tok_s: number | null;
  t2_pp_tok_s: number | null;
  t2_tg_tok_s: number | null;
  moe_hit_rate_small_pct: number | null;
  moe_uploaded_small_mib: number | null;
  direct_io_read_mib: number | null;
  fa_fallback_warn: number | null;
  pinned_mib: number | null;
  free_ram_gb: number | null;
  commit_used_gb: number | null;
  vram_used_mib: number | null;
  vram_free_mib: number | null;
}

export function loadOptimizationAB(): OptRow[] {
  const records = parseCsvRecords(path.join(PROCESSED_DIR, 'optimization_ab.csv'));
  return records.map((r) => ({
    config: r.config,
    group: r.group,
    phase_label: r.phase_label,
    context: Number(r.context),
    kv_type: r.kv_type,
    cache_mib: Number(r.cache_mib),
    cpu_share: Number(r.cpu_share),
    load_mode: r.load_mode,
    direct_io_env: r.direct_io_env,
    direct_io_active: r.direct_io_active,
    batch_ubatch: r.batch_ubatch,
    threads_tb: r.threads_tb,
    load_s: numOrNull(r.load_s),
    t1_pp_tok_s: numOrNull(r.t1_pp_tok_s),
    t1_tg_tok_s: numOrNull(r.t1_tg_tok_s),
    t2_pp_tok_s: numOrNull(r.t2_pp_tok_s),
    t2_tg_tok_s: numOrNull(r.t2_tg_tok_s),
    moe_hit_rate_small_pct: numOrNull(r.moe_hit_rate_small_pct),
    moe_uploaded_small_mib: numOrNull(r.moe_uploaded_small_mib),
    direct_io_read_mib: numOrNull(r.direct_io_read_mib),
    fa_fallback_warn: numOrNull(r.fa_fallback_warn),
    pinned_mib: numOrNull(r.pinned_mib),
    free_ram_gb: numOrNull(r.free_ram_gb),
    commit_used_gb: numOrNull(r.commit_used_gb),
    vram_used_mib: numOrNull(r.vram_used_mib),
    vram_free_mib: numOrNull(r.vram_free_mib),
  }));
}

export function byConfig(rows: SummaryRow[], config: string): SummaryRow {
  const found = rows.find((r) => r.config === config);
  if (!found) throw new Error(`Missing config in summary.csv: ${config}`);
  return found;
}

export function byOptConfig(rows: OptRow[], config: string): OptRow {
  const found = rows.find((r) => r.config === config);
  if (!found) throw new Error(`Missing config in optimization_ab.csv: ${config}`);
  return found;
}

export interface S4SummaryRow {
  config: string;
  stage: string;
  n: number;
  warm_tg_mean: number | null;
  warm_tg_sd: number | null;
  warm_tg_ci_lo: number | null;
  warm_tg_ci_hi: number | null;
  warm_pp_mean: number | null;
  warm_pp_sd: number | null;
  cold_tg_mean: number | null;
  cold_tg_sd: number | null;
  cold_pp_mean: number | null;
  cold_pp_sd: number | null;
  parity_tg_mean: number | null;
  parity_tg_sd: number | null;
  python_tg_mean: number | null;
  arabic_tg_mean: number | null;
  long_ctx_pp_mean: number | null;
  long_ctx_tg_mean: number | null;
  hit_rate_mean: number | null;
  hit_rate_sd: number | null;
  uploaded_mib_mean: number | null;
  cache_mib_mean: number | null;
  cpu_share_pct: number | null;
  bench_pp512_mean: number | null;
  bench_pp512_sd: number | null;
  bench_tg128_mean: number | null;
  bench_tg128_sd: number | null;
  vram_peak_mean: number | null;
  vram_free_post_mean: number | null;
  typeperf_ded_mean: number | null;
  typeperf_shr_mean: number | null;
  power_mean_w: number | null;
  power_peak_w: number | null;
  gpu_j_per_tok_mean: number | null;
  gpu_j_per_tok_sd: number | null;
  gpu_tok_per_w_mean: number | null;
  rxpci_mean_mbs: number | null;
  rxpci_peak_mbs: number | null;
  txpci_mean_mbs: number | null;
  txpci_peak_mbs: number | null;
  dio_read_mib_mean: number | null;
}

export interface H7ReplayRow {
  cache_mib: number;
  slots: number;
  capacity_fraction: number;
  share: number;
  replay_skip0_hit_pct: number;
  replay_skip256_hit_pct: number;
  live_h3_hit_pct: number | null;
  upload_gib_per_token: number;
  cpu_gib_per_token: number;
}

export interface S4Comparisons {
  comparisons: {
    name: string;
    field: string;
    arm_a: string;
    arm_b: string;
    n_a: number;
    n_b: number;
    mean_a: number;
    sd_a: number;
    ci95_a: [number, number];
    mean_b: number;
    sd_b: number;
    ci95_b: [number, number];
    cohen_d: number;
    ratio: number;
    ratio_ci95: [number, number];
    verdict: string;
  }[];
  h3_curve: {
    all_points: [number, number][];
    r2_linear_all: number;
    pre_cliff_r2_linear: number;
    pre_cliff_second_differences: number[];
  };
}

export function loadS4Summary(): S4SummaryRow[] {
  const records = parseCsvRecords(path.join(PROCESSED_DIR, 's4_summary.csv'));
  return records.map((r) => ({
    config: r.config,
    stage: r.stage,
    n: Number(r.n),
    warm_tg_mean: numOrNull(r.warm_tg_mean),
    warm_tg_sd: numOrNull(r.warm_tg_sd),
    warm_tg_ci_lo: numOrNull(r.warm_tg_ci_lo),
    warm_tg_ci_hi: numOrNull(r.warm_tg_ci_hi),
    warm_pp_mean: numOrNull(r.warm_pp_mean),
    warm_pp_sd: numOrNull(r.warm_pp_sd),
    cold_tg_mean: numOrNull(r.cold_tg_mean),
    cold_tg_sd: numOrNull(r.cold_tg_sd),
    cold_pp_mean: numOrNull(r.cold_pp_mean),
    cold_pp_sd: numOrNull(r.cold_pp_sd),
    parity_tg_mean: numOrNull(r.parity_tg_mean),
    parity_tg_sd: numOrNull(r.parity_tg_sd),
    python_tg_mean: numOrNull(r.python_tg_mean),
    arabic_tg_mean: numOrNull(r.arabic_tg_mean),
    long_ctx_pp_mean: numOrNull(r.long_ctx_pp_mean),
    long_ctx_tg_mean: numOrNull(r.long_ctx_tg_mean),
    hit_rate_mean: numOrNull(r.hit_rate_mean),
    hit_rate_sd: numOrNull(r.hit_rate_sd),
    uploaded_mib_mean: numOrNull(r.uploaded_mib_mean),
    cache_mib_mean: numOrNull(r.cache_mib_mean),
    cpu_share_pct: numOrNull(r.cpu_share_pct),
    bench_pp512_mean: numOrNull(r.bench_pp512_mean),
    bench_pp512_sd: numOrNull(r.bench_pp512_sd),
    bench_tg128_mean: numOrNull(r.bench_tg128_mean),
    bench_tg128_sd: numOrNull(r.bench_tg128_sd),
    vram_peak_mean: numOrNull(r.vram_peak_mean),
    vram_free_post_mean: numOrNull(r.vram_free_post_mean),
    typeperf_ded_mean: numOrNull(r.typeperf_ded_mean),
    typeperf_shr_mean: numOrNull(r.typeperf_shr_mean),
    power_mean_w: numOrNull(r.power_mean_w),
    power_peak_w: numOrNull(r.power_peak_w),
    gpu_j_per_tok_mean: numOrNull(r.gpu_j_per_tok_mean),
    gpu_j_per_tok_sd: numOrNull(r.gpu_j_per_tok_sd),
    gpu_tok_per_w_mean: numOrNull(r.gpu_tok_per_w_mean),
    rxpci_mean_mbs: numOrNull(r.rxpci_mean_mbs),
    rxpci_peak_mbs: numOrNull(r.rxpci_peak_mbs),
    txpci_mean_mbs: numOrNull(r.txpci_mean_mbs),
    txpci_peak_mbs: numOrNull(r.txpci_peak_mbs),
    dio_read_mib_mean: numOrNull(r.dio_read_mib_mean),
  }));
}

export function loadH7Replay(): H7ReplayRow[] {
  const records = parseCsvRecords(path.join(PROCESSED_DIR, 'h7_trace_replay.csv'));
  return records.map((r) => ({
    cache_mib: Number(r.cache_mib),
    slots: Number(r.slots),
    capacity_fraction: Number(r.capacity_fraction),
    share: Number(r.share),
    replay_skip0_hit_pct: Number(r.replay_skip0_hit_pct),
    replay_skip256_hit_pct: Number(r.replay_skip256_hit_pct),
    live_h3_hit_pct: numOrNull(r.live_h3_hit_pct),
    upload_gib_per_token: Number(r.upload_gib_per_token),
    cpu_gib_per_token: Number(r.cpu_gib_per_token),
  }));
}

export function loadS4Comparisons(): S4Comparisons {
  return JSON.parse(fs.readFileSync(path.join(PROCESSED_DIR, 's4_comparisons.json'), 'utf8')) as S4Comparisons;
}

export function byS4Config(rows: S4SummaryRow[], config: string): S4SummaryRow {
  const found = rows.find((r) => r.config === config);
  if (!found) throw new Error(`Missing config in s4_summary.csv: ${config}`);
  return found;
}
