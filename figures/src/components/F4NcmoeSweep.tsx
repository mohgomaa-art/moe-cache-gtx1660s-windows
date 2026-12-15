import React from 'react';
import { SummaryRow, SystemFacts } from '../data.js';
import { Annotation, Axis, ErrorBar, FigureFrame, Grid, Line } from '../components/Primitives.js';
import { THEME } from '../theme.js';

interface SweepPoint {
  nCpuMoe: number;
  config: string;
  ppMean: number;
  ppSd: number;
  tgMean: number;
  tgSd: number;
}

function extractSweepPoints(rows: SummaryRow[], prefix: string): SweepPoint[] {
  return rows
    .filter((r) => r.config.startsWith(prefix) && r.pp_mean !== null && r.tg_mean !== null)
    .map((r) => ({
      nCpuMoe: Number(r.config.split('_').pop()),
      config: r.config,
      ppMean: r.pp_mean as number,
      ppSd: r.pp_sd ?? 0,
      tgMean: r.tg_mean as number,
      tgSd: r.tg_sd ?? 0,
    }))
    .sort((a, b) => b.nCpuMoe - a.nCpuMoe);
}

export function F4NcmoeSweep({ summary, facts }: { summary: SummaryRow[]; facts: SystemFacts }) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;

  const s1Points = extractSweepPoints(summary, 'prior_bench_ncmoe_');
  const s2Bench = extractSweepPoints(summary, 'bench_ncmoe_');
  const s2Cliff = extractSweepPoints(summary, 'cliff_ncmoe_');

  const plotX = 136;
  const plotW = 1580;
  const xPad = 24;
  const nMin = 48;
  const nMax = 24;
  // Left-to-right shows decreasing n_cpu_moe with clean axis margin inset
  const scaleX = (n: number) => plotX + xPad + ((nMin - n) / (nMin - nMax)) * (plotW - 2 * xPad);

  const xTickVals = [48, 46, 44, 42, 40, 38, 36, 34, 32, 30, 28, 26, 24];
  const xTicks = xTickVals.map((n) => ({ pos: scaleX(n), label: String(n) }));

  // Top panel: Prefill pp512 (0..180)
  const ppY = 200;
  const ppH = 310;
  const ppMax = 180;
  const scalePP = (v: number) => ppY + ppH - (v / ppMax) * ppH;
  const ppYTicks = [0, 45, 90, 135, 180].map((v) => ({ pos: scalePP(v), label: String(v) }));

  // Bottom panel: Decode tg128 (0..26)
  const tgY = 600;
  const tgH = 310;
  const tgMax = 26;
  const scaleTG = (v: number) => tgY + tgH - (v / tgMax) * tgH;
  const tgYTicks = [0, 6, 12, 18, 24].map((v) => ({ pos: scaleTG(v), label: String(v) }));

  const s1Cliff26 = s1Points.find((p) => p.nCpuMoe === 26);
  const s2Cliff26 = s2Cliff.find((p) => p.nCpuMoe === 26);

  return (
    <FigureFrame
      title="Figure 4. Prefill and decode throughput across -ncmoe offload levels"
      subtitle={`Decreasing N moves more of the ${facts.model_layers} expert layers onto GPU. M1d typeperf at N=26: shared GPU ${facts.m1d_ncmoe26_shared_mib.toFixed(1)} MiB (${facts.cliff_cause_label}).`}
      footer="Source: benchmarks/processed/summary.csv | Session 2 (n=5 at N=48..40; n=3 at N=28,26) kept separate from Session 1 (r=3)."
    >
      {/* Legend */}
      <g transform="translate(136, 148)">
        <line x1={0} y1={8} x2={34} y2={8} stroke={c.accent} strokeWidth={2.5} />
        <rect x={12} y={3} width={10} height={10} fill={c.accent} />
        <text x={44} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Session 2 controlled (N=48..40 r=5, N=28/26 n=3)
        </text>

        <line x1={510} y1={8} x2={544} y2={8} stroke={c.secondary} strokeWidth={2} strokeDasharray="7 5" />
        <circle cx={527} cy={8} r={4.5} fill={c.bg} stroke={c.secondary} strokeWidth={1.5} />
        <text x={554} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Session 1 exploratory (N=48..24, r=3)
        </text>

        <circle cx={930} cy={8} r={5} fill={c.alert} />
        <text x={944} y={13} fontFamily={fSans} fontSize={14} fill={c.alert}>
          Session 1 prefill drop at N=26 (cause unconfirmed)
        </text>
      </g>

      {/* Top Panel: Prefill */}
      <Grid
        x={plotX}
        y={ppY}
        width={plotW}
        height={ppH}
        yTicks={ppYTicks.map((t) => t.pos)}
        xTicks={xTicks.map((t) => t.pos)}
      />
      <Axis
        x={plotX}
        y={ppY}
        width={plotW}
        height={ppH}
        yTicks={ppYTicks}
        xTicks={xTicks.map((t) => ({ ...t, label: '' }))}
        yLabel="Panel A: Prefill pp512 (tok/s)"
      />
      <Line points={s1Points.map((p) => ({ x: scaleX(p.nCpuMoe), y: scalePP(p.ppMean) }))} color={c.secondary} dashed />
      <Line points={s2Bench.map((p) => ({ x: scaleX(p.nCpuMoe), y: scalePP(p.ppMean) }))} color={c.accent} strokeWidth={2.5} />
      <Line points={s2Cliff.map((p) => ({ x: scaleX(p.nCpuMoe), y: scalePP(p.ppMean) }))} color={c.accent} strokeWidth={2.5} />

      {s1Points.map((p) => (
        <g key={`s1-pp-${p.nCpuMoe}`}>
          <circle
            cx={scaleX(p.nCpuMoe)}
            cy={scalePP(p.ppMean)}
            r={p.nCpuMoe === 26 ? 6 : 4.5}
            fill={p.nCpuMoe === 26 ? c.alert : c.bg}
            stroke={p.nCpuMoe === 26 ? c.alert : c.secondary}
            strokeWidth={1.8}
            data-verify-key={`${p.config}.pp_mean`}
            data-verify-val={p.ppMean.toFixed(4)}
          />
        </g>
      ))}
      {[...s2Bench, ...s2Cliff].map((p) => (
        <g key={`s2-pp-${p.nCpuMoe}`}>
          <ErrorBar
            cx={scaleX(p.nCpuMoe)}
            cy={scalePP(p.ppMean)}
            yMin={scalePP(Math.min(ppMax, p.ppMean + p.ppSd))}
            yMax={scalePP(Math.max(0, p.ppMean - p.ppSd))}
            color={c.accent}
          />
          <rect
            x={scaleX(p.nCpuMoe) - 4.5}
            y={scalePP(p.ppMean) - 4.5}
            width={9}
            height={9}
            fill={c.accent}
            data-verify-key={`${p.config}.pp_mean`}
            data-verify-val={p.ppMean.toFixed(4)}
          />
        </g>
      ))}

      {s1Cliff26 ? (
        <Annotation
          x1={scaleX(26)}
          y1={scalePP(s1Cliff26.ppMean)}
          x2={scaleX(28) - 18}
          y2={scalePP(22)}
          label={`S1 N=26 drop: ${s1Cliff26.ppMean.toFixed(2)} tok/s`}
          sublabel="M1d cause unconfirmed"
          color={c.alert}
          anchor="end"
        />
      ) : null}
      {s2Cliff26 ? (
        <Annotation
          x1={scaleX(26)}
          y1={scalePP(s2Cliff26.ppMean)}
          x2={scaleX(28) - 18}
          y2={ppY + 34}
          label={`S2 N=26: ${s2Cliff26.ppMean.toFixed(2)} tok/s`}
          sublabel={`Shared GPU: ${facts.m1d_ncmoe26_shared_mib.toFixed(1)} MiB`}
          color={c.accent}
          anchor="end"
        />
      ) : null}

      {/* Bottom Panel: Decode */}
      <Grid
        x={plotX}
        y={tgY}
        width={plotW}
        height={tgH}
        yTicks={tgYTicks.map((t) => t.pos)}
        xTicks={xTicks.map((t) => t.pos)}
      />
      <Axis
        x={plotX}
        y={tgY}
        width={plotW}
        height={tgH}
        yTicks={tgYTicks}
        xTicks={xTicks}
        yLabel="Panel B: Decode tg128 (tok/s)"
        xLabel="CPU-resident expert layers (-ncmoe N)"
      />
      <Line points={s1Points.map((p) => ({ x: scaleX(p.nCpuMoe), y: scaleTG(p.tgMean) }))} color={c.secondary} dashed />
      <Line points={s2Bench.map((p) => ({ x: scaleX(p.nCpuMoe), y: scaleTG(p.tgMean) }))} color={c.accent} strokeWidth={2.5} />
      <Line points={s2Cliff.map((p) => ({ x: scaleX(p.nCpuMoe), y: scaleTG(p.tgMean) }))} color={c.accent} strokeWidth={2.5} />

      {s1Points.map((p) => (
        <circle
          key={`s1-tg-${p.nCpuMoe}`}
          cx={scaleX(p.nCpuMoe)}
          cy={scaleTG(p.tgMean)}
          r={4.5}
          fill={c.bg}
          stroke={c.secondary}
          strokeWidth={1.8}
          data-verify-key={`${p.config}.tg_mean`}
          data-verify-val={p.tgMean.toFixed(4)}
        />
      ))}
      {[...s2Bench, ...s2Cliff].map((p) => (
        <g key={`s2-tg-${p.nCpuMoe}`}>
          <ErrorBar
            cx={scaleX(p.nCpuMoe)}
            cy={scaleTG(p.tgMean)}
            yMin={scaleTG(Math.min(tgMax, p.tgMean + p.tgSd))}
            yMax={scaleTG(Math.max(0, p.tgMean - p.tgSd))}
            color={c.accent}
          />
          <rect
            x={scaleX(p.nCpuMoe) - 4.5}
            y={scaleTG(p.tgMean) - 4.5}
            width={9}
            height={9}
            fill={c.accent}
            data-verify-key={`${p.config}.tg_mean`}
            data-verify-val={p.tgMean.toFixed(4)}
          />
        </g>
      ))}
    </FigureFrame>
  );
}
