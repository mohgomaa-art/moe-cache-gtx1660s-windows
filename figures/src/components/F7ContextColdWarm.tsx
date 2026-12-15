import React from 'react';
import { byConfig, RunRow, SummaryRow } from '../data.js';
import { Axis, Bar, ErrorBar, FigureFrame, Grid } from '../components/Primitives.js';
import { THEME } from '../theme.js';

function calcWallSd(runs: RunRow[], config: string): number {
  const vals = runs.filter((r) => r.config === config && r.wall_s !== null).map((r) => r.wall_s as number);
  if (vals.length < 2) return 0;
  const mean = vals.reduce((a, b) => a + b, 0) / vals.length;
  const variance = vals.reduce((acc, x) => acc + (x - mean) ** 2, 0) / (vals.length - 1);
  return Math.sqrt(variance);
}

export function F7ContextColdWarm({
  summary,
  runs,
}: {
  summary: SummaryRow[];
  runs: RunRow[];
}) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;

  // Panel A: Confounded Session 1 Context Comparison
  const s1_8k = byConfig(summary, 'prior_server_cache_3584_8k');
  const s1_16k = byConfig(summary, 'prior_server_cache_3072_16k');

  const pAx = 120;
  const pAy = 250;
  const pAw = 680;
  const pAh = 640;
  const yMaxA = 120;
  const scaleYA = (v: number) => pAy + pAh - (v / yMaxA) * pAh;
  const yTicksA = [0, 30, 60, 90, 120].map((v) => ({ pos: scaleYA(v), label: String(v) }));

  const groupsA = [
    {
      label: '8K + cache 3584 (n=2)',
      pp: s1_8k.pp_mean ?? 0,
      ppSd: s1_8k.pp_sd ?? 0,
      tg: s1_8k.tg_mean ?? 0,
      tgSd: s1_8k.tg_sd ?? 0,
      cfg: s1_8k.config,
    },
    {
      label: '16K + cache 3072 (n=1)',
      pp: s1_16k.pp_mean ?? 0,
      ppSd: s1_16k.pp_sd ?? 0,
      tg: s1_16k.tg_mean ?? 0,
      tgSd: s1_16k.tg_sd ?? 0,
      cfg: s1_16k.config,
    },
  ];

  // Panel B: Controlled M1e Cold vs Warm First-Prompt Latency (seconds)
  const cwConfigs = [
    { row: byConfig(summary, 'm1e_cold_cpu_moe_8k'), label: 'cpu-moe cold' },
    { row: byConfig(summary, 'm1e_warm_cpu_moe_8k'), label: 'cpu-moe warm' },
    { row: byConfig(summary, 'm1e_cold_cache_3584_8k'), label: 'cache3584 cold' },
    { row: byConfig(summary, 'm1e_warm_cache_3584_8k'), label: 'cache3584 warm' },
  ];

  const pBx = 980;
  const pBy = 250;
  const pBw = 740;
  const pBh = 640;
  const yMaxB = 100;
  const scaleYB = (v: number) => pBy + pBh - (v / yMaxB) * pBh;
  const yTicksB = [0, 25, 50, 75, 100].map((v) => ({ pos: scaleYB(v), label: String(v) }));

  return (
    <FigureFrame
      title="Figure 7. Context length comparison and cold-vs-warm prompt latency"
      subtitle="Left panel shows Session 1 (confounded cache change); right panel isolates Session 2 M1e cold vs warm latency (n=3)."
      footer="Source: benchmarks/processed/summary.csv & runs.csv | Bars start at 0; error bars denote +/- 1 SD."
    >
      {/* Panel A */}
      <text x={80} y={176} fontFamily={fSans} fontSize={18} fontWeight={700} fill={c.text}>
        Panel A: 8K vs 16K Context (Session 1, Confounded)
      </text>
      <text x={80} y={202} fontFamily={fSans} fontSize={14} fill={c.secondary}>
        8K + cache 3072 isolation control not run (M1 halted); two variables changed.
      </text>

      <Grid x={pAx} y={pAy} width={pAw} height={pAh} yTicks={yTicksA.map((t) => t.pos)} />
      <Axis
        x={pAx}
        y={pAy}
        width={pAw}
        height={pAh}
        yTicks={yTicksA}
        xTicks={groupsA.map((g, i) => ({ pos: pAx + (i + 0.5) * (pAw / 2), label: g.label }))}
        yLabel="Throughput (tok/s)"
      />

      {groupsA.map((g, i) => {
        const cx = pAx + (i + 0.5) * (pAw / 2);
        const bw = 68;
        const gap = 16;
        const ppX = cx - bw - gap / 2;
        const tgX = cx + gap / 2;
        const ppTop = scaleYA(g.pp);
        const tgTop = scaleYA(g.tg);
        return (
          <g key={g.cfg}>
            <Bar
              x={ppX}
              y={ppTop}
              width={bw}
              height={pAy + pAh - ppTop}
              fill={c.accent}
              dataKey={`${g.cfg}.pp_mean`}
              dataVal={g.pp}
            />
            {g.ppSd > 0 ? (
              <ErrorBar
                cx={ppX + bw / 2}
                cy={ppTop}
                yMin={scaleYA(Math.min(yMaxA, g.pp + g.ppSd))}
                yMax={scaleYA(Math.max(0, g.pp - g.ppSd))}
                color={c.text}
              />
            ) : null}
            <text x={ppX + bw / 2} y={scaleYA(g.pp + g.ppSd) - 10} textAnchor="middle" fontFamily={fMono} fontSize={14} fill={c.text}>
              pp {g.pp.toFixed(1)}
            </text>

            <Bar
              x={tgX}
              y={tgTop}
              width={bw}
              height={pAy + pAh - tgTop}
              fill={c.neutralBar}
              dataKey={`${g.cfg}.tg_mean`}
              dataVal={g.tg}
            />
            {g.tgSd > 0 ? (
              <ErrorBar
                cx={tgX + bw / 2}
                cy={tgTop}
                yMin={scaleYA(Math.min(yMaxA, g.tg + g.tgSd))}
                yMax={scaleYA(Math.max(0, g.tg - g.tgSd))}
                color={c.text}
              />
            ) : null}
            <text x={tgX + bw / 2} y={scaleYA(g.tg + g.tgSd) - 10} textAnchor="middle" fontFamily={fMono} fontSize={14} fill={c.text}>
              tg {g.tg.toFixed(1)}
            </text>
          </g>
        );
      })}

      {/* Panel A Legend */}
      <g transform="translate(460, 268)">
        <rect x={0} y={0} width={14} height={14} fill={c.accent} />
        <text x={20} y={12} fontFamily={fSans} fontSize={14} fill={c.text}>Prefill pp (tok/s)</text>
        <rect x={160} y={0} width={14} height={14} fill={c.neutralBar} />
        <text x={180} y={12} fontFamily={fSans} fontSize={14} fill={c.text}>Decode tg (tok/s)</text>
      </g>

      {/* Panel B */}
      <text x={940} y={176} fontFamily={fSans} fontSize={18} fontWeight={700} fill={c.text}>
        Panel B: Cold vs Warm Prompt Latency (Session 2 M1e, n=3)
      </text>
      <text x={940} y={202} fontFamily={fSans} fontSize={14} fill={c.secondary}>
        Prompt 1 (en_math, 48 in / ~500 out tokens, cache_n &lt;= 1); wall seconds
      </text>

      <Grid x={pBx} y={pBy} width={pBw} height={pBh} yTicks={yTicksB.map((t) => t.pos)} />
      <Axis
        x={pBx}
        y={pBy}
        width={pBw}
        height={pBh}
        yTicks={yTicksB}
        xTicks={cwConfigs.map((item, i) => ({
          pos: pBx + (i + 0.5) * (pBw / cwConfigs.length),
          label: item.label,
        }))}
        yLabel="Total turn wall latency (seconds)"
      />

      {cwConfigs.map((item, i) => {
        const wall = item.row.wall_mean ?? 0;
        const wallSd = calcWallSd(runs, item.row.config);
        const cx = pBx + (i + 0.5) * (pBw / cwConfigs.length);
        const bw = 90;
        const bx = cx - bw / 2;
        const top = scaleYB(wall);
        const isWarm = item.row.cold_or_warm === 'warm';

        return (
          <g key={item.row.config}>
            <Bar
              x={bx}
              y={top}
              width={bw}
              height={pBy + pBh - top}
              fill={isWarm ? c.accent : c.neutralBar}
              dataKey={`${item.row.config}.wall_mean`}
              dataVal={wall}
            />
            <ErrorBar
              cx={cx}
              cy={top}
              yMin={scaleYB(Math.min(yMaxB, wall + wallSd))}
              yMax={scaleYB(Math.max(0, wall - wallSd))}
              color={c.text}
            />
            <text
              x={cx}
              y={scaleYB(Math.min(yMaxB - 2, wall + wallSd)) - 26}
              textAnchor="middle"
              fontFamily={fMono}
              fontSize={14}
              fontWeight={700}
              fill={c.text}
            >
              {`${wall.toFixed(1)} +/- ${wallSd.toFixed(1)}s`}
            </text>
            <text
              x={cx}
              y={scaleYB(Math.min(yMaxB - 2, wall + wallSd)) - 8}
              textAnchor="middle"
              fontFamily={fMono}
              fontSize={14}
              fill={isWarm ? c.accent : c.secondary}
            >
              {`pp ${(item.row.pp_mean ?? 0).toFixed(1)} tok/s`}
            </text>
          </g>
        );
      })}
    </FigureFrame>
  );
}
