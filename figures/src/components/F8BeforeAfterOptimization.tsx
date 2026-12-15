import React from 'react';
import { byOptConfig, OptRow } from '../data.js';
import { Axis, Bar, FigureFrame, Grid } from '../components/Primitives.js';
import { THEME } from '../theme.js';

interface OptBarItem {
  row: OptRow;
  label: string;
  tier: 'before' | 'after' | 'rejected';
}

export function F8BeforeAfterOptimization({ optRows }: { optRows: OptRow[] }) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;

  const panelAItems: OptBarItem[] = [
    { row: byOptConfig(optRows, 'opt_32k_q4q4_s95_auto_dio'), label: 'Before auto DIO=on (32K q4)', tier: 'before' },
    { row: byOptConfig(optRows, 'opt_32k_q4q4_s95_dio1'), label: 'Before DIO=1 (32K q4)', tier: 'before' },
    { row: byOptConfig(optRows, 'opt_dio0_noreg_32k_q4q4'), label: 'After low-RAM mmap (32K q4)', tier: 'after' },
    { row: byOptConfig(optRows, 'opt_dio0_pin_32k_q4q4'), label: 'After pinned DIO=0 (32K q4)', tier: 'after' },
    { row: byOptConfig(optRows, 'opt_dio0_32k_q4q4_fastflags'), label: 'After fastflags (32K q4)', tier: 'after' },
    { row: byOptConfig(optRows, 'opt_dio0_pin_32k_q8q8'), label: 'After pinned DIO=0 (32K q8)', tier: 'after' },
    { row: byOptConfig(optRows, 'opt_dio0_pin_64k_q4q4'), label: 'After pinned DIO=0 (64K q4)', tier: 'after' },
    { row: byOptConfig(optRows, 'opt_dio0_s00_32k_q4q4'), label: 'Rejected share=0.0 (32K q4)', tier: 'rejected' },
    { row: byOptConfig(optRows, 'opt_dio0_32k_q4q4_ngram_reuse'), label: 'Rejected ngram-cache (32K)', tier: 'rejected' },
    { row: byOptConfig(optRows, 'opt_32k_q5q4_s95'), label: 'Rejected q5/q4 FA-drop (32K)', tier: 'rejected' },
  ];

  const memItems: OptBarItem[] = [
    { row: byOptConfig(optRows, 'opt_32k_q4q4_s95_auto_dio'), label: 'Before auto DIO=on', tier: 'before' },
    { row: byOptConfig(optRows, 'opt_32k_q4q4_s95_dio1'), label: 'Before DIO=1', tier: 'before' },
    { row: byOptConfig(optRows, 'opt_dio0_pin_32k_q8q8'), label: 'After 32K q8/q8', tier: 'after' },
    { row: byOptConfig(optRows, 'opt_dio0_pin_64k_q4q4'), label: 'After 64K q4/q4', tier: 'after' },
    { row: byOptConfig(optRows, 'opt_dio0_32k_q4q4_fastflags'), label: 'After fastflags 32K', tier: 'after' },
    { row: byOptConfig(optRows, 'opt_dio0_noreg_32k_q4q4'), label: 'After low-RAM mmap', tier: 'after' },
  ];

  // Panel A geometry
  const aPx = 64;
  const aPy = 228;
  const aPw = 1010;
  const aPh = 720;
  const aLabelW = 295;
  const aPlotX = aPx + aLabelW;
  const aPlotW = aPw - aLabelW - 110;
  const aXMax = 25;
  const aScaleX = (v: number) => aPlotX + (v / aXMax) * aPlotW;
  const aXTicks = [0, 5, 10, 15, 20, 25].map((v) => ({ pos: aScaleX(v), label: String(v) }));
  const aRowH = aPh / panelAItems.length;

  // Panel B geometry (Commit GB)
  const bPx = 1124;
  const bLabelW = 190;
  const bPlotX = bPx + bLabelW;
  const bPlotW = 1736 - bPlotX - 96;
  const bPy = 228;
  const bPh = 294;
  const bXMax = 30;
  const bScaleX = (v: number) => bPlotX + (v / bXMax) * bPlotW;
  const bXTicks = [0, 10, 20, 30].map((v) => ({ pos: bScaleX(v), label: String(v) }));
  const bRowH = bPh / memItems.length;

  // Panel C geometry (VRAM free MiB)
  const cPy = 654;
  const cPh = 294;
  const cXMax = 1200;
  const cScaleX = (v: number) => bPlotX + (v / cXMax) * bPlotW;
  const cXTicks = [0, 400, 800, 1200].map((v) => ({ pos: cScaleX(v), label: String(v) }));

  function barColors(tier: OptBarItem['tier']) {
    if (tier === 'before') {
      return {
        t1Fill: '#D1D5DB',
        t1Stroke: c.neutralBar,
        t2Fill: c.neutralBar,
        t2Stroke: undefined,
      };
    }
    if (tier === 'after') {
      return {
        t1Fill: c.accentSoft,
        t1Stroke: c.accent,
        t2Fill: c.accent,
        t2Stroke: undefined,
      };
    }
    return {
      t1Fill: '#F3F4F6',
      t1Stroke: c.neutralBar,
      t2Fill: '#9CA3AF',
      t2Stroke: c.text,
    };
  }

  return (
    <FigureFrame
      title="Figure 8. Before vs after desktop optimization (Session 3, 32K/64K, n=1)"
      subtitle="Two-turn server trials on desktop workload (~9.5 GiB free RAM; isolated from S1/S2). Before hits direct-I/O & 26 GiB commit stall."
      footer="Source: benchmarks/processed/optimization_ab.csv | n=1 per config under active desktop load; zero-origin linear axes."
    >
      {/* Legend */}
      <g transform="translate(64, 150)">
        <rect x={0} y={0} width={16} height={16} fill={c.neutralBar} />
        <text x={24} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Before baseline (DIO=on, c3072)
        </text>
        <rect x={286} y={0} width={16} height={16} fill={c.accent} />
        <text x={310} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          After optimized (DIO=0, c2560/2048)
        </text>
        <rect x={600} y={0} width={16} height={16} fill={c.accentSoft} stroke={c.accent} strokeWidth={1} />
        <text x={624} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Top bar = Turn 1 (cold) / Bottom bar = Turn 2 (warm KV)
        </text>
        <rect x={1066} y={0} width={16} height={16} fill="#9CA3AF" stroke={c.text} strokeWidth={1} />
        <text x={1090} y={13} fontFamily={fSans} fontSize={14} fill={c.text}>
          Rejected ablation (high upload / load / FA drop)
        </text>
      </g>

      {/* Panel A */}
      <g>
        <text x={aPx} y={aPy - 18} fontFamily={fSans} fontSize={18} fontWeight={700} fill={c.text}>
          Panel A: Decode throughput Turn 1 vs Turn 2 (llama-server, n=1)
        </text>
        <Grid x={aPlotX} y={aPy} width={aPlotW} height={aPh} yTicks={[]} xTicks={aXTicks.map((t) => t.pos)} />
        <Axis
          x={aPlotX}
          y={aPy}
          width={aPlotW}
          height={aPh}
          yTicks={[]}
          xTicks={aXTicks}
          xLabel="Decode throughput (tok/s)"
        />
        {panelAItems.map((item, idx) => {
          const cy = aPy + idx * aRowH + aRowH / 2;
          const t1 = item.row.t1_tg_tok_s ?? 0;
          const t2 = item.row.t2_tg_tok_s ?? 0;
          const w1 = aScaleX(t1) - aPlotX;
          const w2 = aScaleX(t2) - aPlotX;
          const col = barColors(item.tier);
          const barH = 18;
          return (
            <g key={item.row.config}>
              {idx > 0 ? (
                <line
                  x1={aPlotX}
                  y1={aPy + idx * aRowH}
                  x2={aPlotX + aPlotW}
                  y2={aPy + idx * aRowH}
                  stroke={c.grid}
                  strokeWidth={1}
                />
              ) : null}
              <text
                x={aPlotX - 10}
                y={cy + 5}
                textAnchor="end"
                fontFamily={fMono}
                fontSize={14}
                fill={c.text}
              >
                {item.label}
              </text>
              <Bar
                x={aPlotX}
                y={cy - barH - 2}
                width={w1}
                height={barH}
                fill={col.t1Fill}
                stroke={col.t1Stroke}
                dataKey={`opt.${item.row.config}.t1_tg_tok_s`}
                dataVal={t1}
              />
              <text
                x={aScaleX(t1) + 8}
                y={cy - 6}
                fontFamily={fMono}
                fontSize={14}
                fill={c.secondary}
              >
                {`${t1.toFixed(2)} T1`}
              </text>
              <Bar
                x={aPlotX}
                y={cy + 2}
                width={w2}
                height={barH}
                fill={col.t2Fill}
                stroke={col.t2Stroke}
                dataKey={`opt.${item.row.config}.t2_tg_tok_s`}
                dataVal={t2}
              />
              <text
                x={aScaleX(t2) + 8}
                y={cy + 16}
                fontFamily={fMono}
                fontSize={14}
                fontWeight={700}
                fill={c.text}
              >
                {`${t2.toFixed(2)} T2`}
              </text>
            </g>
          );
        })}
      </g>

      {/* Panel B: Commit Charge */}
      <g>
        <text x={bPx} y={bPy - 18} fontFamily={fSans} fontSize={18} fontWeight={700} fill={c.text}>
          Panel B: System commit charge (GiB)
        </text>
        <Grid x={bPlotX} y={bPy} width={bPlotW} height={bPh} yTicks={[]} xTicks={bXTicks.map((t) => t.pos)} />
        <Axis
          x={bPlotX}
          y={bPy}
          width={bPlotW}
          height={bPh}
          yTicks={[]}
          xTicks={bXTicks}
          xLabel="Windows commit charge (GiB)"
        />
        {memItems.map((item, idx) => {
          const cy = bPy + idx * bRowH + bRowH / 2;
          const val = item.row.commit_used_gb ?? 0;
          const barH = 24;
          const fill = item.tier === 'before' ? c.neutralBar : c.accent;
          return (
            <g key={`commit-${item.row.config}`}>
              <text
                x={bPlotX - 10}
                y={cy + 5}
                textAnchor="end"
                fontFamily={fMono}
                fontSize={14}
                fill={c.text}
              >
                {item.label}
              </text>
              <Bar
                x={bPlotX}
                y={cy - barH / 2}
                width={bScaleX(val) - bPlotX}
                height={barH}
                fill={fill}
                dataKey={`opt.${item.row.config}.commit_used_gb`}
                dataVal={val}
              />
              <text
                x={bScaleX(val) + 8}
                y={cy + 5}
                fontFamily={fMono}
                fontSize={14}
                fill={c.text}
              >
                {val.toFixed(2)}
              </text>
            </g>
          );
        })}
      </g>

      {/* Panel C: Dedicated VRAM Free */}
      <g>
        <text x={bPx} y={cPy - 18} fontFamily={fSans} fontSize={18} fontWeight={700} fill={c.text}>
          Panel C: Dedicated VRAM free (MiB of 6144)
        </text>
        <Grid x={bPlotX} y={cPy} width={bPlotW} height={cPh} yTicks={[]} xTicks={cXTicks.map((t) => t.pos)} />
        <Axis
          x={bPlotX}
          y={cPy}
          width={bPlotW}
          height={cPh}
          yTicks={[]}
          xTicks={cXTicks}
          xLabel="Free VRAM headroom (MiB, nvidia-smi)"
        />
        {memItems.map((item, idx) => {
          const cy = cPy + idx * bRowH + bRowH / 2;
          const val = item.row.vram_free_mib ?? 0;
          const barH = 24;
          const fill = item.tier === 'before' ? c.neutralBar : c.accent;
          return (
            <g key={`vram-${item.row.config}`}>
              <text
                x={bPlotX - 10}
                y={cy + 5}
                textAnchor="end"
                fontFamily={fMono}
                fontSize={14}
                fill={c.text}
              >
                {item.label}
              </text>
              <Bar
                x={bPlotX}
                y={cy - barH / 2}
                width={cScaleX(val) - bPlotX}
                height={barH}
                fill={fill}
                dataKey={`opt.${item.row.config}.vram_free_mib`}
                dataVal={val}
              />
              <text
                x={cScaleX(val) + 8}
                y={cy + 5}
                fontFamily={fMono}
                fontSize={14}
                fill={c.text}
              >
                {String(Math.round(val))}
              </text>
            </g>
          );
        })}
      </g>
    </FigureFrame>
  );
}
