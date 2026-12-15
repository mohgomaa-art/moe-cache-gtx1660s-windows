import React from 'react';
import { byConfig, SummaryRow } from '../data.js';
import { Axis, Bar, ErrorBar, FigureFrame, Grid } from '../components/Primitives.js';
import { THEME } from '../theme.js';

interface BarSpec {
  row: SummaryRow;
  label: string;
}

export function F3DecodeThroughput({ summary }: { summary: SummaryRow[] }) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;

  const benchItems: BarSpec[] = [
    { row: byConfig(summary, 'bench_ncmoe_48'), label: '-ncmoe 48 (S2, r=5)' },
    { row: byConfig(summary, 'bench_ncmoe_44'), label: '-ncmoe 44 (S2, r=5)' },
    { row: byConfig(summary, 'bench_ncmoe_40'), label: '-ncmoe 40 (S2, r=5)' },
    { row: byConfig(summary, 'prior_bench_ncmoe_32'), label: '-ncmoe 32 (S1, r=3)' },
    { row: byConfig(summary, 'cliff_ncmoe_28'), label: '-ncmoe 28 (S2, n=3)' },
    { row: byConfig(summary, 'cliff_ncmoe_26'), label: '-ncmoe 26 (S2, n=3)' },
  ];

  const serverItems: BarSpec[] = [
    { row: byConfig(summary, 'prior_server_cpu_moe_8k'), label: '--cpu-moe 8K (S1, n=1, mixed)' },
    { row: byConfig(summary, 'm1e_warm_cpu_moe_8k'), label: '--cpu-moe 8K p1 (S2, n=3, warm)' },
    { row: byConfig(summary, 'prior_server_ncmoe_32_8k'), label: '-ncmoe 32 8K (S1, n=1, warm)' },
    { row: byConfig(summary, 'prior_server_cache_1536_8k'), label: 'cache 1536 8K (S1, n=1, warm)' },
    { row: byConfig(summary, 'prior_server_cache_3584_8k'), label: 'cache 3584 8K (S1, n=2, warm)' },
    { row: byConfig(summary, 'prior_server_cache_3072_16k'), label: 'cache 3072 16K (S1, n=1, warm)' },
    { row: byConfig(summary, 'm1e_warm_cache_3584_8k'), label: 'cache 3584 8K p1 (S2, n=3, warm)' },
  ];

  const xMax = 40;
  const xStep = 10;

  function renderPanel(
    title: string,
    items: BarSpec[],
    px: number,
    py: number,
    pw: number,
    ph: number,
    labelWidth: number
  ) {
    const plotX = px + labelWidth;
    const plotW = pw - labelWidth - 130;
    const rowH = ph / items.length;
    const barH = Math.min(34, rowH * 0.56);

    const scaleX = (v: number) => plotX + (v / xMax) * plotW;
    const xTicks = [0, 10, 20, 30, 40].map((v) => ({ pos: scaleX(v), label: String(v) }));

    return (
      <g>
        <text x={px} y={py - 18} fontFamily={fSans} fontSize={18} fontWeight={700} fill={c.text}>
          {title}
        </text>
        <Grid x={plotX} y={py} width={plotW} height={ph} yTicks={[]} xTicks={xTicks.map((t) => t.pos)} />
        <Axis
          x={plotX}
          y={py}
          width={plotW}
          height={ph}
          yTicks={[]}
          xTicks={xTicks}
          xLabel="Decode throughput (tok/s)"
        />
        {items.map((item, idx) => {
          const mean = item.row.tg_mean ?? 0;
          const sd = item.row.tg_sd ?? 0;
          const nShown = item.row.reported_repeats;
          const cy = py + idx * rowH + rowH / 2;
          const barY = cy - barH / 2;
          const barW = scaleX(mean) - plotX;
          const isS2 = item.row.session === 'session_2_controlled';
          const fill = isS2 ? c.accent : c.neutralBar;
          const valLabel =
            item.row.n > 1 || item.row.reported_repeats > 1
              ? `${mean.toFixed(2)} +/- ${sd.toFixed(2)} (n=${nShown})`
              : `${mean.toFixed(2)} (n=1)`;
          const errMin = scaleX(Math.max(0, mean - sd));
          const errMax = scaleX(Math.min(xMax, mean + sd));

          return (
            <g key={item.row.config}>
              <text
                x={plotX - 10}
                y={cy + 5}
                textAnchor="end"
                fontFamily={fMono}
                fontSize={14}
                fill={c.text}
              >
                {item.label}
              </text>
              <Bar
                x={plotX}
                y={barY}
                width={barW}
                height={barH}
                fill={fill}
                dataKey={`${item.row.config}.tg_mean`}
                dataVal={mean}
              />
              {sd > 0 ? (
                <ErrorBar
                  cx={scaleX(mean)}
                  cy={cy}
                  xMin={errMin}
                  xMax={errMax}
                  horizontal
                  color={c.text}
                />
              ) : null}
              <text
                x={Math.max(errMax, scaleX(mean)) + 8}
                y={cy + 5}
                fontFamily={fMono}
                fontSize={14}
                fill={c.text}
              >
                {valLabel}
              </text>
            </g>
          );
        })}
      </g>
    );
  }

  return (
    <FigureFrame
      title="Figure 3. Decode throughput by placement across bench and server runs"
      subtitle="Panels keep llama-bench (ctx 640) separate from llama-server (8K/16K). S2 = Session 2 controlled; S1 = Session 1 exploratory."
      footer="Source: benchmarks/processed/summary.csv | Error bars show +/- 1 SD where replicates > 1; zero-origin linear tok/s axis."
    >
      {/* Legend */}
      <g transform="translate(80, 152)">
        <rect x={0} y={0} width={16} height={16} fill={c.accent} />
        <text x={24} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Session 2 controlled (M1c/M1d/M1e, n=3 to 5)
        </text>
        <rect x={420} y={0} width={16} height={16} fill={c.neutralBar} />
        <text x={444} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Session 1 exploratory (n=1 server or r=3 bench)
        </text>
      </g>

      {renderPanel('Panel A: llama-bench (tg128, context=640)', benchItems, 64, 232, 790, 720, 210)}
      {renderPanel('Panel B: llama-server (5-prompt or p1, 8K/16K)', serverItems, 900, 232, 836, 720, 290)}
    </FigureFrame>
  );
}
