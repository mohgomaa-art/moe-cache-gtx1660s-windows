import React from 'react';
import { byS4Config, S4Comparisons, S4SummaryRow } from '../data.js';
import { Axis, Bar, ErrorBar, FigureFrame, Grid } from '../components/Primitives.js';
import { THEME } from '../theme.js';

export function F10ContextSharePower({
  s4Summary,
  s4Comp,
}: {
  s4Summary: S4SummaryRow[];
  s4Comp: S4Comparisons;
}) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;

  // Panel A: H6 context isolation (cache=2048, q4_0)
  const h6Ctxs = [4096, 8192, 16384, 32768, 65536];
  const h6Labels = ['4K', '8K', '16K', '32K', '64K'];
  const h6Rows = h6Ctxs.map((ctx, i) => ({
    label: h6Labels[i],
    row: byS4Config(s4Summary, `s4_h6_ctx_${ctx}`),
  }));

  const axA = 136;
  const ayA = 228;
  const awA = 700;
  const ahA = 270;
  const yMaxA = 36;
  const scaleYA = (v: number) => ayA + ahA - (v / yMaxA) * ahA;
  const yTicksA = [0, 9, 18, 27, 36].map((v) => ({ pos: scaleYA(v), label: String(v) }));
  const groupWA = awA / h6Rows.length;
  const barWA = 40;
  const xTicksA = h6Rows.map((item, idx) => ({
    pos: axA + (idx + 0.5) * groupWA,
    label: item.label,
  }));

  // Panel B: H9 share (0.00, 0.50, 0.95, 0.99) -> rxpci_mean_mbs
  const h9Shares = [
    { key: 's4_h9_share_000', label: '0.00' },
    { key: 's4_h9_share_050', label: '0.50' },
    { key: 's4_h9_share_095', label: '0.95' },
    { key: 's4_h9_share_099', label: '0.99' },
  ];
  const h9Rows = h9Shares.map((s) => ({ label: s.label, row: byS4Config(s4Summary, s.key) }));
  const axB = 1016;
  const ayB = 228;
  const awB = 700;
  const ahB = 270;
  const yMaxB = 3800;
  const scaleYB = (v: number) => ayB + ahB - (v / yMaxB) * ahB;
  const yTicksB = [0, 950, 1900, 2850, 3800].map((v) => ({ pos: scaleYB(v), label: String(v) }));
  const groupWB = awB / h9Rows.length;
  const barWB = 84;
  const xTicksB = h9Rows.map((item, idx) => ({
    pos: axB + (idx + 0.5) * groupWB,
    label: `share ${item.label}`,
  }));

  // Panel C: H5 GPU Board Power (W) and GPU J/token (cache_3584_s95 vs cpu_moe)
  const h1Cache = byS4Config(s4Summary, 's4_h1_cache_3584_s95');
  const h1Cpu = byS4Config(s4Summary, 's4_h1_cpu_moe');
  const axC1 = 136;
  const awC1 = 290;
  const ayC = 635;
  const ahC = 280;
  const scaleYC1 = (v: number) => ayC + ahC - (v / 80) * ahC;
  const yTicksC1 = [0, 20, 40, 60, 80].map((v) => ({ pos: scaleYC1(v), label: String(v) }));
  const axC2 = 546;
  const awC2 = 290;
  const scaleYC2 = (v: number) => ayC + ahC - (v / 4.5) * ahC;
  const yTicksC2 = [0, 1.5, 3.0, 4.5].map((v) => ({ pos: scaleYC2(v), label: v.toFixed(1) }));
  const barWC = 76;

  // Panel D: S3 DIRECT_IO=0 vs 1 at 32K q4_0 cache=2560
  const dio0 = byS4Config(s4Summary, 's4_s3_32k_q4_dio0');
  const dio1 = byS4Config(s4Summary, 's4_s3_32k_q4_dio1');
  const axD = 1016;
  const ayD = 635;
  const awD = 700;
  const ahD = 280;
  const scaleYD = (v: number) => ayD + ahD - (v / 36) * ahD;
  const yTicksD = [0, 9, 18, 27, 36].map((v) => ({ pos: scaleYD(v), label: String(v) }));
  const barWD = 86;

  const h5Comp = s4Comp.comparisons.find((x) => x.field === 'gpu_j_per_token');
  const h5Verdict = h5Comp ? `${h5Comp.ratio.toFixed(2)}x [${h5Comp.ratio_ci95[0].toFixed(2)}, ${h5Comp.ratio_ci95[1].toFixed(2)}] ${h5Comp.verdict}` : '';

  return (
    <FigureFrame
      title="Figure 10. Context isolation, cpu-share PCIe RX, power, and DIRECT_IO"
      subtitle={`Controlled n=3 arms: 4K..64K constant cache=2048 q4_0 (H6); cpu-share rxpci drop (H9); GPU board power (H5); DIRECT_IO (S3).`}
      footer="Source: benchmarks/processed/{s4_summary.csv,s4_comparisons.json} | Telemetry: nvidia-smi dmon + /metrics (n=3 per condition)."
    >
      {/* Panel A */}
      <text x={axA} y={166} fontFamily={fSans} fontSize={16} fontWeight={700} fill={c.text}>
        A. H6 Context isolation (cache=2048 MiB, q4_0/q4_0)
      </text>
      <g transform={`translate(${axA}, 182)`}>
        <rect x={0} y={2} width={12} height={12} fill={c.accent} />
        <text x={18} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Warm en_math (constant ~27.8)
        </text>
        <rect x={250} y={2} width={12} height={12} fill={c.neutralBar} />
        <text x={268} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          3266-tok prompt (~20.2-23.2)
        </text>
      </g>
      <Grid x={axA} y={ayA} width={awA} height={ahA} yTicks={yTicksA.map((t) => t.pos)} />
      <Axis
        x={axA}
        y={ayA}
        width={awA}
        height={ahA}
        yTicks={yTicksA}
        xTicks={xTicksA}
        yLabel="Decode (tok/s)"
        xLabel="Context (-c)"
      />
      {h6Rows.map((item, idx) => {
        const cx = axA + (idx + 0.5) * groupWA;
        const wTg = item.row.warm_tg_mean ?? 0;
        const wSd = item.row.warm_tg_sd ?? 0;
        const lTg = item.row.long_ctx_tg_mean ?? 0;
        const y1 = scaleYA(wTg);
        const y2 = scaleYA(lTg);
        return (
          <g key={`h6-${item.label}`}>
            <Bar
              x={cx - barWA - 4}
              y={y1}
              width={barWA}
              height={ayA + ahA - y1}
              fill={c.accent}
              dataKey={`s4.${item.row.config}.warm_tg_mean`}
              dataVal={wTg}
            />
            <ErrorBar
              cx={cx - barWA / 2 - 4}
              cy={y1}
              yMin={scaleYA(wTg + wSd)}
              yMax={scaleYA(Math.max(0, wTg - wSd))}
              capWidth={8}
              color={c.text}
            />
            <text
              x={cx - barWA / 2 - 4}
              y={y1 - 8}
              textAnchor="middle"
              fontFamily={fMono}
              fontSize={14}
              fill={c.text}
            >
              {wTg.toFixed(1)}
            </text>

            <Bar
              x={cx + 4}
              y={y2}
              width={barWA}
              height={ayA + ahA - y2}
              fill={c.neutralBar}
              dataKey={`s4.${item.row.config}.long_ctx_tg_mean`}
              dataVal={lTg}
            />
            <text
              x={cx + barWA / 2 + 4}
              y={y2 - 8}
              textAnchor="middle"
              fontFamily={fMono}
              fontSize={14}
              fill={c.text}
            >
              {lTg.toFixed(1)}
            </text>
          </g>
        );
      })}

      {/* Panel B */}
      <text x={axB} y={166} fontFamily={fSans} fontSize={16} fontWeight={700} fill={c.text}>
        B. H9 --moe-cache-cpu-share vs PCIe RX bandwidth (cache=3584)
      </text>
      <text x={axB} y={194} fontFamily={fSans} fontSize={14} fill={c.secondary}>
        Bars = mean nvidia-smi rxpci (MB/s); labels show decode tok/s and cache hit rate (%).
      </text>
      <Grid x={axB} y={ayB} width={awB} height={ahB} yTicks={yTicksB.map((t) => t.pos)} />
      <Axis
        x={axB}
        y={ayB}
        width={awB}
        height={ahB}
        yTicks={yTicksB}
        xTicks={xTicksB}
        yLabel="Mean PCIe RX (MB/s)"
        xLabel="--moe-cache-cpu-share"
      />
      {h9Rows.map((item, idx) => {
        const cx = axB + (idx + 0.5) * groupWB;
        const rx = item.row.rxpci_mean_mbs ?? 0;
        const tg = item.row.warm_tg_mean ?? 0;
        const hit = item.row.hit_rate_mean ?? 0;
        const y = scaleYB(rx);
        const isDefault = item.label === '0.95';
        return (
          <g key={`h9-${item.label}`}>
            <Bar
              x={cx - barWB / 2}
              y={y}
              width={barWB}
              height={ayB + ahB - y}
              fill={isDefault ? c.accent : c.accentSoft}
              stroke={c.accent}
              dataKey={`s4.${item.row.config}.rxpci_mean_mbs`}
              dataVal={rx}
            />
            <text
              x={cx}
              y={y - 24}
              textAnchor="middle"
              fontFamily={fMono}
              fontSize={14}
              fontWeight={isDefault ? 700 : 400}
              fill={c.text}
            >
              {`${rx.toFixed(0)} MB/s`}
            </text>
            <text
              x={cx}
              y={y - 6}
              textAnchor="middle"
              fontFamily={fMono}
              fontSize={14}
              fill={c.secondary}
            >
              {`${tg.toFixed(1)} t/s | ${hit.toFixed(1)}%`}
            </text>
          </g>
        );
      })}

      {/* Panel C1 + C2 */}
      <text x={axC1} y={576} fontFamily={fSans} fontSize={16} fontWeight={700} fill={c.text}>
        C. H5 GPU board power vs GPU-only energy per token (8K q8_0)
      </text>
      <text x={axC1} y={604} fontFamily={fSans} fontSize={14} fill={c.secondary}>
        GPU board only (CPU/DRAM omitted); GPU J/tok ratio {h5Verdict}.
      </text>

      {/* C1: Mean Power W */}
      <Grid x={axC1} y={ayC} width={awC1} height={ahC} yTicks={yTicksC1.map((t) => t.pos)} />
      <Axis
        x={axC1}
        y={ayC}
        width={awC1}
        height={ahC}
        yTicks={yTicksC1}
        xTicks={[
          { pos: axC1 + awC1 * 0.3, label: 'cache 3584' },
          { pos: axC1 + awC1 * 0.72, label: 'cpu-moe' },
        ]}
        yLabel="GPU mean power (W)"
      />
      {[
        { row: h1Cache, cx: axC1 + awC1 * 0.3, fill: c.accent },
        { row: h1Cpu, cx: axC1 + awC1 * 0.72, fill: c.neutralBar },
      ].map((b, idx) => {
        const val = b.row.power_mean_w ?? 0;
        const y = scaleYC1(val);
        return (
          <g key={`c1-${idx}`}>
            <Bar
              x={b.cx - barWC / 2}
              y={y}
              width={barWC}
              height={ayC + ahC - y}
              fill={b.fill}
              dataKey={`s4.${b.row.config}.power_mean_w`}
              dataVal={val}
            />
            <text x={b.cx} y={y - 8} textAnchor="middle" fontFamily={fMono} fontSize={14} fill={c.text}>
              {`${val.toFixed(1)} W`}
            </text>
          </g>
        );
      })}

      {/* C2: GPU J/tok */}
      <Grid x={axC2} y={ayC} width={awC2} height={ahC} yTicks={yTicksC2.map((t) => t.pos)} />
      <Axis
        x={axC2}
        y={ayC}
        width={awC2}
        height={ahC}
        yTicks={yTicksC2}
        xTicks={[
          { pos: axC2 + awC2 * 0.3, label: 'cache 3584' },
          { pos: axC2 + awC2 * 0.72, label: 'cpu-moe' },
        ]}
        yLabel="GPU energy (J / tok)"
      />
      {[
        { row: h1Cache, cx: axC2 + awC2 * 0.3, fill: c.accent },
        { row: h1Cpu, cx: axC2 + awC2 * 0.72, fill: c.neutralBar },
      ].map((b, idx) => {
        const val = b.row.gpu_j_per_tok_mean ?? 0;
        const sd = b.row.gpu_j_per_tok_sd ?? 0;
        const y = scaleYC2(val);
        return (
          <g key={`c2-${idx}`}>
            <Bar
              x={b.cx - barWC / 2}
              y={y}
              width={barWC}
              height={ayC + ahC - y}
              fill={b.fill}
              dataKey={`s4.${b.row.config}.gpu_j_per_tok_mean`}
              dataVal={val}
            />
            <ErrorBar
              cx={b.cx}
              cy={y}
              yMin={scaleYC2(val + sd)}
              yMax={scaleYC2(Math.max(0, val - sd))}
              capWidth={10}
              color={c.text}
            />
            <text
              x={b.cx}
              y={scaleYC2(val + sd) - 10}
              textAnchor="middle"
              fontFamily={fMono}
              fontSize={14}
              fill={c.text}
            >
              {`${val.toFixed(2)} J/t`}
            </text>
          </g>
        );
      })}

      {/* Panel D */}
      <text x={axD} y={576} fontFamily={fSans} fontSize={16} fontWeight={700} fill={c.text}>
        D. S3 GGML_CUDA_DIRECT_IO at 32K q4_0 (cache=2560 MiB, n=3)
      </text>
      <g transform={`translate(${axD}, 592)`}>
        <rect x={0} y={2} width={12} height={12} fill={c.accent} />
        <text x={18} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          DIRECT_IO=0 (mmap + pinned)
        </text>
        <rect x={256} y={2} width={12} height={12} fill={c.neutralBar} />
        <text x={274} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          {`DIRECT_IO=1 (read ${(dio1.dio_read_mib_mean ?? 0).toFixed(0)} MiB)`}
        </text>
      </g>
      <Grid x={axD} y={ayD} width={awD} height={ahD} yTicks={yTicksD.map((t) => t.pos)} />
      <Axis
        x={axD}
        y={ayD}
        width={awD}
        height={ahD}
        yTicks={yTicksD}
        xTicks={[
          { pos: axD + awD * 0.28, label: 'Cold prompt (2.12x)' },
          { pos: axD + awD * 0.72, label: 'Warm prompt' },
        ]}
        yLabel="Decode (tok/s)"
        xLabel="32K q4_0 cache=2560 condition"
      />
      {[
        { row: dio0, field: 'cold_tg_mean' as const, sdField: 'cold_tg_sd' as const, cx: axD + awD * 0.28 - barWD / 2 - 8, fill: c.accent },
        { row: dio1, field: 'cold_tg_mean' as const, sdField: 'cold_tg_sd' as const, cx: axD + awD * 0.28 + barWD / 2 + 8, fill: c.neutralBar },
        { row: dio0, field: 'warm_tg_mean' as const, sdField: 'warm_tg_sd' as const, cx: axD + awD * 0.72 - barWD / 2 - 8, fill: c.accent },
        { row: dio1, field: 'warm_tg_mean' as const, sdField: 'warm_tg_sd' as const, cx: axD + awD * 0.72 + barWD / 2 + 8, fill: c.neutralBar },
      ].map((b, idx) => {
        const val = b.row[b.field] ?? 0;
        const sd = b.row[b.sdField] ?? 0;
        const y = scaleYD(val);
        return (
          <g key={`d-${idx}`}>
            <Bar
              x={b.cx - barWD / 2}
              y={y}
              width={barWD}
              height={ayD + ahD - y}
              fill={b.fill}
              dataKey={`s4.${b.row.config}.${b.field}`}
              dataVal={val}
            />
            <ErrorBar
              cx={b.cx}
              cy={y}
              yMin={scaleYD(val + sd)}
              yMax={scaleYD(Math.max(0, val - sd))}
              capWidth={10}
              color={c.text}
            />
            <text
              x={b.cx}
              y={scaleYD(val + sd) - 10}
              textAnchor="middle"
              fontFamily={fMono}
              fontSize={14}
              fill={c.text}
            >
              {val.toFixed(2)}
            </text>
          </g>
        );
      })}
    </FigureFrame>
  );
}
