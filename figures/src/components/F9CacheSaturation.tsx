import React from 'react';
import { byS4Config, H7ReplayRow, S4Comparisons, S4SummaryRow } from '../data.js';
import { Annotation, Axis, Bar, ErrorBar, FigureFrame, Grid, Line } from '../components/Primitives.js';
import { THEME } from '../theme.js';

export function F9CacheSaturation({
  s4Summary,
  h7Replay,
  s4Comp,
}: {
  s4Summary: S4SummaryRow[];
  h7Replay: H7ReplayRow[];
  s4Comp: S4Comparisons;
}) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;

  const h3Caches = [512, 1024, 1536, 2048, 2560, 3072, 3584, 4096, 4608];
  const h3Rows = h3Caches.map((m) => ({
    cache: m,
    row: byS4Config(s4Summary, `s4_h3_cache_${m}`),
  }));

  // Left Column: Panel A1 (Prefill pp) & A2 (Decode tg) across H3 cache sizes
  const leftX = 136;
  const leftW = 774;
  const slotW = leftW / h3Rows.length;
  const barW = 46;
  const centerX = (idx: number) => leftX + (idx + 0.5) * slotW;

  const ppY = 225;
  const ppH = 225;
  const ppMax = 96;
  const scalePP = (v: number) => ppY + ppH - (v / ppMax) * ppH;
  const ppYTicks = [0, 24, 48, 72, 96].map((v) => ({ pos: scalePP(v), label: String(v) }));

  const tgY = 550;
  const tgH = 355;
  const tgMax = 50;
  const scaleTG = (v: number) => tgY + tgH - (v / tgMax) * tgH;
  const tgYTicks = [0, 10, 20, 30, 40, 50].map((v) => ({ pos: scaleTG(v), label: String(v) }));

  const xTicksA = h3Rows.map((item, idx) => ({
    pos: centerX(idx),
    label: String(item.cache),
  }));

  const row4096 = h3Rows[7].row;
  const row4608 = h3Rows[8].row;
  const preR2 = s4Comp.h3_curve.pre_cliff_r2_linear.toFixed(4);
  const allR2 = s4Comp.h3_curve.r2_linear_all.toFixed(4);
  const sharedDelta = ((row4608.typeperf_shr_mean ?? 0) - (row4096.typeperf_shr_mean ?? 0)).toFixed(0);
  const tgDropPct = (
    (((row4096.warm_tg_mean ?? 0) - (row4608.warm_tg_mean ?? 0)) / (row4096.warm_tg_mean ?? 1)) *
    100
  ).toFixed(1);
  const ppDropPct = (
    (((row4096.warm_pp_mean ?? 0) - (row4608.warm_pp_mean ?? 0)) / (row4096.warm_pp_mean ?? 1)) *
    100
  ).toFixed(1);

  // Right Column: Panel B (H7 trace replay vs live H3 hit rate, 0..100%)
  const rightX = 1040;
  const rightY = 225;
  const rightW = 676;
  const rightH = 680;
  const xPadR = 26;
  const scaleXR = (cacheMib: number) =>
    rightX + xPadR + ((cacheMib - 512) / (5120 - 512)) * (rightW - 2 * xPadR);
  const scaleYR = (pct: number) => rightY + rightH - (pct / 100) * rightH;
  const yTicksR = [0, 20, 40, 60, 80, 100].map((v) => ({ pos: scaleYR(v), label: `${v}%` }));
  const xTicksR = [512, 1024, 2048, 3072, 3584, 4096, 4608, 5120].map((v) => ({
    pos: scaleXR(v),
    label: String(v),
  }));

  const skip0Pts = h7Replay.map((r) => ({
    x: scaleXR(r.cache_mib),
    y: scaleYR(r.replay_skip0_hit_pct),
    row: r,
  }));
  const skip256Pts = h7Replay.map((r) => ({
    x: scaleXR(r.cache_mib),
    y: scaleYR(r.replay_skip256_hit_pct),
    row: r,
  }));

  return (
    <FigureFrame
      title="Figure 9. Cache saturation cliff (4608 MiB) and expert hit-rate replay"
      subtitle={`H3 sweep (n=3): linear pre-cliff R2=${preR2} to peak 4096 MiB (R2=${allR2} overall); at 4608 MiB, WDDM Shared rises +${sharedDelta} MiB.`}
      footer="Source: benchmarks/processed/{s4_summary,h7_trace_replay,s4_comparisons}.* | 8K q8_0, share=0.95 (H3 n=3/pt); H7 trace=51,700 layer records."
    >
      {/* Left Header */}
      <text x={leftX} y={168} fontFamily={fSans} fontSize={16} fontWeight={700} fill={c.text}>
        A. Controlled cache sweep (n=3 per size, 8K q8_0, share 0.95)
      </text>
      <text x={leftX} y={192} fontFamily={fSans} fontSize={14} fill={c.secondary}>
        Top: warm prefill (pp tok/s); Bottom: warm decode (tg tok/s +/- SD). Red = WDDM Shared spill.
      </text>

      {/* Top Panel A1: Prefill */}
      <Grid
        x={leftX}
        y={ppY}
        width={leftW}
        height={ppH}
        yTicks={ppYTicks.map((t) => t.pos)}
      />
      <Axis
        x={leftX}
        y={ppY}
        width={leftW}
        height={ppH}
        yTicks={ppYTicks}
        xTicks={xTicksA.map((t) => ({ pos: t.pos, label: '' }))}
        yLabel="Warm prefill (tok/s)"
      />
      {h3Rows.map((item, idx) => {
        const val = item.row.warm_pp_mean ?? 0;
        const x = centerX(idx) - barW / 2;
        const y = scalePP(val);
        const isCliff = item.cache === 4608;
        const fill = isCliff ? c.alert : item.cache === 4096 ? c.accent : c.accentSoft;
        return (
          <g key={`pp-${item.cache}`}>
            <Bar
              x={x}
              y={y}
              width={barW}
              height={ppY + ppH - y}
              fill={fill}
              stroke={isCliff ? c.alert : c.accent}
              dataKey={`s4.${item.row.config}.warm_pp_mean`}
              dataVal={val}
            />
            <text
              x={centerX(idx)}
              y={y - 8}
              textAnchor="middle"
              fontFamily={fMono}
              fontSize={14}
              fontWeight={isCliff ? 700 : 400}
              fill={isCliff ? c.alert : c.text}
            >
              {val.toFixed(1)}
            </text>
          </g>
        );
      })}
      <Annotation
        x1={centerX(8)}
        y1={scalePP(row4608.warm_pp_mean ?? 0) - 28}
        x2={centerX(8) - 22}
        y2={ppY + 18}
        label={`-${ppDropPct}% prefill drop at 4608 MiB`}
        sublabel={`txpci ${(row4608.txpci_mean_mbs ?? 0).toFixed(0)} MB/s vs ${(row4096.txpci_mean_mbs ?? 0).toFixed(0)}`}
        color={c.alert}
        anchor="end"
      />

      {/* Bottom Panel A2: Decode */}
      <Grid
        x={leftX}
        y={tgY}
        width={leftW}
        height={tgH}
        yTicks={tgYTicks.map((t) => t.pos)}
      />
      <Axis
        x={leftX}
        y={tgY}
        width={leftW}
        height={tgH}
        yTicks={tgYTicks}
        xTicks={xTicksA}
        yLabel="Warm decode (tok/s)"
        xLabel="--moe-cache-mib (MiB)"
      />
      {h3Rows.map((item, idx) => {
        const val = item.row.warm_tg_mean ?? 0;
        const sd = item.row.warm_tg_sd ?? 0;
        const x = centerX(idx) - barW / 2;
        const y = scaleTG(val);
        const isCliff = item.cache === 4608;
        const fill = isCliff ? c.alert : item.cache === 4096 ? c.accent : c.accent;
        return (
          <g key={`tg-${item.cache}`}>
            <Bar
              x={x}
              y={y}
              width={barW}
              height={tgY + tgH - y}
              fill={fill}
              dataKey={`s4.${item.row.config}.warm_tg_mean`}
              dataVal={val}
            />
            <ErrorBar
              cx={centerX(idx)}
              cy={y}
              yMin={scaleTG(val + sd)}
              yMax={scaleTG(Math.max(0, val - sd))}
              capWidth={10}
              color={c.text}
            />
            <text
              x={centerX(idx)}
              y={scaleTG(val + sd) - 10}
              textAnchor="middle"
              fontFamily={fMono}
              fontSize={14}
              fontWeight={item.cache >= 4096 ? 700 : 400}
              fill={isCliff ? c.alert : c.text}
            >
              {val.toFixed(1)}
            </text>
          </g>
        );
      })}
      <Annotation
        x1={centerX(8)}
        y1={scaleTG((row4608.warm_tg_mean ?? 0) + (row4608.warm_tg_sd ?? 0)) - 28}
        x2={centerX(8) - 22}
        y2={tgY + 20}
        label={`WDDM spill: -${tgDropPct}% decode`}
        sublabel={`Shared ${(row4096.typeperf_shr_mean ?? 0).toFixed(0)}->${(row4608.typeperf_shr_mean ?? 0).toFixed(0)} MiB`}
        color={c.alert}
        anchor="end"
      />

      {/* Right Column Header & Legend */}
      <text x={rightX} y={168} fontFamily={fSans} fontSize={16} fontWeight={700} fill={c.text}>
        B. Offline ClassLRU trace replay (H7) vs live hit rate (H3)
      </text>
      <g transform={`translate(${rightX}, 182)`}>
        <line x1={0} y1={8} x2={26} y2={8} stroke={c.accent} strokeWidth={2.5} />
        <circle cx={13} cy={8} r={4} fill={c.accent} />
        <text x={34} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          H7 replay (skip=0)
        </text>

        <line x1={196} y1={8} x2={222} y2={8} stroke={c.secondary} strokeWidth={2} strokeDasharray="6 4" />
        <text x={230} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          H7 replay (skip=256)
        </text>

        <rect x={410} y={3} width={10} height={10} fill={c.bg} stroke={c.text} strokeWidth={2} />
        <text x={428} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Live H3 (n=3)
        </text>
      </g>

      <Grid
        x={rightX}
        y={rightY}
        width={rightW}
        height={rightH}
        yTicks={yTicksR.map((t) => t.pos)}
        xTicks={xTicksR.map((t) => t.pos)}
      />
      <Axis
        x={rightX}
        y={rightY}
        width={rightW}
        height={rightH}
        yTicks={yTicksR}
        xTicks={xTicksR}
        yLabel="MoE cache hit rate (%)"
        xLabel="--moe-cache-mib (MiB)"
      />

      <Line points={skip256Pts} color={c.secondary} dashed strokeWidth={2} />
      <Line points={skip0Pts} color={c.accent} strokeWidth={2.5} />

      {h7Replay.map((r) => {
        const cx = scaleXR(r.cache_mib);
        const cy0 = scaleYR(r.replay_skip0_hit_pct);
        const cy256 = scaleYR(r.replay_skip256_hit_pct);
        const cyLive = r.live_h3_hit_pct !== null ? scaleYR(r.live_h3_hit_pct) : null;
        return (
          <g key={`h7-${r.cache_mib}`}>
            <circle
              cx={cx}
              cy={cy256}
              r={3.5}
              fill={c.bg}
              stroke={c.secondary}
              strokeWidth={1.5}
              data-verify-key={`h7.${r.cache_mib}.replay_skip256_hit_pct`}
              data-verify-val={r.replay_skip256_hit_pct.toFixed(4)}
            />
            <circle
              cx={cx}
              cy={cy0}
              r={4.5}
              fill={c.accent}
              data-verify-key={`h7.${r.cache_mib}.replay_skip0_hit_pct`}
              data-verify-val={r.replay_skip0_hit_pct.toFixed(4)}
            />
            {cyLive !== null ? (
              <rect
                x={cx - 5}
                y={cyLive - 5}
                width={10}
                height={10}
                fill="none"
                stroke={c.text}
                strokeWidth={2}
                data-verify-key={`h7.${r.cache_mib}.live_h3_hit_pct`}
                data-verify-val={(r.live_h3_hit_pct as number).toFixed(4)}
              />
            ) : null}
          </g>
        );
      })}

      {/* Sparse callouts for Panel B */}
      {[512, 2048, 3584, 4096, 5120].map((m) => {
        const r = h7Replay.find((x) => x.cache_mib === m);
        if (!r) return null;
        const cx = scaleXR(m);
        const cy = scaleYR(r.replay_skip0_hit_pct);
        const liveStr = r.live_h3_hit_pct !== null ? ` / ${r.live_h3_hit_pct.toFixed(1)}%` : '';
        return (
          <text
            key={`lbl-h7-${m}`}
            x={m === 5120 ? cx - 8 : cx + 8}
            y={cy + (m === 5120 ? 22 : 22)}
            textAnchor={m === 5120 ? 'end' : 'start'}
            fontFamily={fMono}
            fontSize={14}
            fill={c.text}
          >
            {`${r.replay_skip0_hit_pct.toFixed(1)}%${liveStr}`}
          </text>
        );
      })}
    </FigureFrame>
  );
}
