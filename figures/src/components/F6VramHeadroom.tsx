import React from 'react';
import { SummaryRow, SystemFacts } from '../data.js';
import { Axis, Bar, FigureFrame, Grid } from '../components/Primitives.js';
import { THEME } from '../theme.js';

export function F6VramHeadroom({
  summary,
  facts,
}: {
  summary: SummaryRow[];
  facts: SystemFacts;
}) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;

  const vramRows = summary
    .filter((r) => r.vram_used_mean !== null && r.vram_free_mean !== null)
    .sort((a, b) => a.config.localeCompare(b.config));

  const plotX = 340;
  const plotY = 200;
  const plotW = 1040;
  const plotH = 770;
  const xMax = facts.vram_total_mib;

  const scaleX = (v: number) => plotX + (v / xMax) * plotW;
  const xTickVals = [0, 1024, 2048, 3072, 4096, 5120, 6144];
  const xTicks = xTickVals.map((v) => ({ pos: scaleX(v), label: String(v) }));

  const rowH = plotH / vramRows.length;
  const barH = Math.min(28, rowH * 0.62);

  return (
    <FigureFrame
      title="Figure 6. Peak GPU VRAM used vs free headroom per configuration"
      subtitle="Method: 1 Hz nvidia-smi peak sampling (Session 2 controlled runs; Session 1 omitted saved GPU logs)."
      footer={`Source: benchmarks/processed/summary.csv | Total board VRAM: ${facts.vram_total_mib} MiB (${facts.gpu}).`}
    >
      {/* Legend */}
      <g transform="translate(340, 148)">
        <rect x={0} y={0} width={16} height={16} fill={c.accent} />
        <text x={24} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Peak VRAM used (MiB)
        </text>
        <rect x={230} y={0} width={16} height={16} fill={c.headroom} stroke={c.secondary} strokeWidth={1} />
        <text x={254} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Minimum free VRAM headroom (MiB)
        </text>
        <line x1={570} y1={8} x2={606} y2={8} stroke={c.text} strokeWidth={1.5} strokeDasharray="4 4" />
        <text x={614} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          6144 MiB physical limit (gap = ~177 MiB reserved)
        </text>
      </g>

      <Grid x={plotX} y={plotY} width={plotW} height={plotH} yTicks={[]} xTicks={xTicks.map((t) => t.pos)} />
      <Axis
        x={plotX}
        y={plotY}
        width={plotW}
        height={plotH}
        yTicks={[]}
        xTicks={xTicks}
        xLabel="GPU memory (MiB, nvidia-smi)"
      />

      {/* 6144 MiB limit line */}
      <line
        x1={scaleX(xMax)}
        y1={plotY}
        x2={scaleX(xMax)}
        y2={plotY + plotH}
        stroke={c.text}
        strokeWidth={1.5}
        strokeDasharray="4 4"
      />

      {vramRows.map((row, idx) => {
        const used = row.vram_used_mean ?? 0;
        const free = row.vram_free_mean ?? 0;
        const cy = pyCenter(plotY, idx, rowH);
        const by = cy - barH / 2;
        const usedW = scaleX(used) - plotX;
        const freeW = scaleX(used + free) - scaleX(used);

        return (
          <g key={row.config}>
            <text
              x={plotX - 12}
              y={cy + 5}
              textAnchor="end"
              fontFamily={fMono}
              fontSize={14}
              fill={c.text}
            >
              {row.config}
            </text>
            <Bar
              x={plotX}
              y={by}
              width={usedW}
              height={barH}
              fill={c.accent}
              dataKey={`${row.config}.vram_used_mean`}
              dataVal={used}
            />
            <Bar
              x={plotX + usedW}
              y={by}
              width={freeW}
              height={barH}
              fill={c.headroom}
              stroke={c.secondary}
              dataKey={`${row.config}.vram_free_mean`}
              dataVal={free}
            />
            <text
              x={scaleX(xMax) + 14}
              y={cy + 5}
              fontFamily={fMono}
              fontSize={14}
              fill={c.text}
            >
              {`${used.toFixed(0)} used / ${free.toFixed(0)} free (n=${row.n})`}
            </text>
          </g>
        );
      })}
    </FigureFrame>
  );
}

function pyCenter(plotY: number, idx: number, rowH: number): number {
  return plotY + idx * rowH + rowH / 2;
}
