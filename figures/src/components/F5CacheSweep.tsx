import React from 'react';
import { byConfig, SummaryRow } from '../data.js';
import { Axis, ErrorBar, FigureFrame, Grid } from '../components/Primitives.js';
import { THEME } from '../theme.js';

export function F5CacheSweep({ summary }: { summary: SummaryRow[] }) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;

  const s1Points = [
    { row: byConfig(summary, 'prior_server_cpu_moe_8k'), note: 'n=1 (mixed prompt 1 cold)' },
    { row: byConfig(summary, 'prior_server_cache_1536_8k'), note: 'n=1 (warm, share 0.95)' },
    { row: byConfig(summary, 'prior_server_cache_3584_8k'), note: 'n=2 (warm, share 0.95)' },
  ];

  const s2Points = [
    { row: byConfig(summary, 'm1e_warm_cpu_moe_8k'), note: 'M1e p1 warm (n=3)' },
    { row: byConfig(summary, 'm1e_warm_cache_3584_8k'), note: 'M1e p1 warm (n=3)' },
  ];

  const unmeasured = [1024, 2048, 2560, 3072];

  const plotX = 140;
  const plotY = 230;
  const plotW = 1560;
  const plotH = 660;
  const xPad = 24;

  const xMax = 4096;
  const yMax = 40;
  const scaleX = (v: number) => plotX + xPad + (v / xMax) * (plotW - 2 * xPad);
  const scaleY = (v: number) => plotY + plotH - (v / yMax) * plotH;

  const xTickVals = [0, 1024, 1536, 2048, 2560, 3072, 3584, 4096];
  const xTicks = xTickVals.map((v) => ({ pos: scaleX(v), label: String(v) }));
  const yTicks = [0, 10, 20, 30, 40].map((v) => ({ pos: scaleY(v), label: String(v) }));

  return (
    <FigureFrame
      title="Figure 5. Decode throughput across measured GPU MoE cache sizes"
      subtitle="Points shown strictly as measured (no line drawn across unmeasured cache sizes 1024, 2048, 2560, 3072 MiB; M1 halted)."
      footer="Source: benchmarks/processed/summary.csv | 8K context, q8_0 KV, --cpu-moe + --moe-cache-cpu-share 0.95 (when cache > 0)."
    >
      {/* Legend */}
      <g transform="translate(140, 152)">
        <circle cx={8} cy={8} r={6} fill={c.bg} stroke={c.neutralBar} strokeWidth={2} />
        <text x={24} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Session 1: llama-server 5-prompt weighted decode (n=1 at 0 &amp; 1536; n=2 at 3584)
        </text>
        <rect x={680} y={2} width={12} height={12} fill={c.accent} />
        <text x={702} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Session 2 M1e: llama-server warm prompt 1 (n=3 at 0 &amp; 3584)
        </text>
      </g>

      <Grid
        x={plotX}
        y={plotY}
        width={plotW}
        height={plotH}
        yTicks={yTicks.map((t) => t.pos)}
        xTicks={xTicks.map((t) => t.pos)}
      />

      {/* Explicit unmeasured vertical markers (no interpolated line) */}
      {unmeasured.map((mib) => (
        <g key={`unm-${mib}`}>
          <line
            x1={scaleX(mib)}
            y1={plotY}
            x2={scaleX(mib)}
            y2={plotY + plotH}
            stroke={c.grid}
            strokeWidth={1.5}
            strokeDasharray="4 4"
          />
          <text
            x={scaleX(mib)}
            y={plotY + 24}
            textAnchor="middle"
            fontFamily={fMono}
            fontSize={14}
            fill={c.secondary}
          >
            not measured
          </text>
        </g>
      ))}

      <Axis
        x={plotX}
        y={plotY}
        width={plotW}
        height={plotH}
        yTicks={yTicks}
        xTicks={xTicks}
        yLabel="Decode throughput (tok/s)"
        xLabel="GPU MoE cache size (--moe-cache-mib, MiB)"
      />

      {/* Session 1 points */}
      {s1Points.map(({ row, note }) => {
        const yVal = row.tg_mean ?? 0;
        const sd = row.tg_sd ?? 0;
        const cx = scaleX(row.cache_mib);
        const cy = scaleY(yVal);
        const anchor = row.cache_mib === 3584 ? 'end' : 'start';
        const dx = row.cache_mib === 3584 ? -14 : 14;
        const dy = row.cache_mib === 0 ? 18 : -10;
        return (
          <g key={row.config}>
            {sd > 0 ? (
              <ErrorBar
                cx={cx}
                cy={cy}
                yMin={scaleY(Math.min(yMax, yVal + sd))}
                yMax={scaleY(Math.max(0, yVal - sd))}
                color={c.neutralBar}
              />
            ) : null}
            <circle
              cx={cx}
              cy={cy}
              r={7}
              fill={c.bg}
              stroke={c.neutralBar}
              strokeWidth={2.2}
              data-verify-key={`${row.config}.tg_mean`}
              data-verify-val={yVal.toFixed(4)}
            />
            <text
              x={cx + dx}
              y={cy + dy}
              textAnchor={anchor}
              fontFamily={fMono}
              fontSize={14}
              fontWeight={700}
              fill={c.text}
            >
              {sd > 0 ? `${yVal.toFixed(2)} +/- ${sd.toFixed(2)} tok/s` : `${yVal.toFixed(2)} tok/s`}
            </text>
            <text
              x={cx + dx}
              y={cy + dy + 20}
              textAnchor={anchor}
              fontFamily={fSans}
              fontSize={14}
              fill={c.secondary}
            >
              {note}
            </text>
          </g>
        );
      })}

      {/* Session 2 M1e points */}
      {s2Points.map(({ row, note }) => {
        const yVal = row.tg_mean ?? 0;
        const sd = row.tg_sd ?? 0;
        const cx = scaleX(row.cache_mib);
        const cy = scaleY(yVal);
        const anchor = row.cache_mib === 3584 ? 'end' : 'start';
        const dx = row.cache_mib === 3584 ? -14 : 14;
        const dy = -16;
        return (
          <g key={row.config}>
            <ErrorBar
              cx={cx}
              cy={cy}
              yMin={scaleY(Math.min(yMax, yVal + sd))}
              yMax={scaleY(Math.max(0, yVal - sd))}
              color={c.accent}
            />
            <rect
              x={cx - 6}
              y={cy - 6}
              width={12}
              height={12}
              fill={c.accent}
              data-verify-key={`${row.config}.tg_mean`}
              data-verify-val={yVal.toFixed(4)}
            />
            <text
              x={cx + dx}
              y={cy + dy}
              textAnchor={anchor}
              fontFamily={fMono}
              fontSize={14}
              fontWeight={700}
              fill={c.accent}
            >
              {`${yVal.toFixed(2)} +/- ${sd.toFixed(2)} tok/s`}
            </text>
            <text
              x={cx + dx}
              y={cy + dy + 20}
              textAnchor={anchor}
              fontFamily={fSans}
              fontSize={14}
              fill={c.accent}
            >
              {note}
            </text>
          </g>
        );
      })}
    </FigureFrame>
  );
}
