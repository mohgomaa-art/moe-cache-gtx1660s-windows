import React from 'react';
import { byConfig, SummaryRow, SystemFacts } from '../data.js';
import { THEME } from '../theme.js';

export function SocialPreview({
  summary,
  facts,
}: {
  summary: SummaryRow[];
  facts: SystemFacts;
}) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;
  const w = THEME.socialWidth;
  const h = THEME.socialHeight;

  const cpuWarm = byConfig(summary, 'm1e_warm_cpu_moe_8k');
  const cacheWarm = byConfig(summary, 'm1e_warm_cache_3584_8k');
  const cliff26 = byConfig(summary, 'cliff_ncmoe_26');
  const s1Cache3584 = byConfig(summary, 'prior_server_cache_3584_8k');

  const stats = [
    {
      label: 'CPU-Only MoE (M1e p1 warm, n=3)',
      value: `${(cpuWarm.tg_mean ?? 0).toFixed(2)} tok/s`,
      sub: `pp ${(cpuWarm.pp_mean ?? 0).toFixed(1)} tok/s | wall ${(cpuWarm.wall_mean ?? 0).toFixed(1)}s`,
      key: `${cpuWarm.config}.tg_mean`,
      val: cpuWarm.tg_mean ?? 0,
    },
    {
      label: '3584 MiB MoE Cache (M1e p1 warm, n=3)',
      value: `${(cacheWarm.tg_mean ?? 0).toFixed(2)} tok/s`,
      sub: `5-prompt S1 (n=2): ${(s1Cache3584.tg_mean ?? 0).toFixed(2)} tok/s`,
      key: `${cacheWarm.config}.tg_mean`,
      val: cacheWarm.tg_mean ?? 0,
    },
    {
      label: 'M1d Cliff Test at -ncmoe 26 (n=3)',
      value: `${(cliff26.pp_mean ?? 0).toFixed(1)} tok/s pp`,
      sub: `Shared GPU: ${facts.m1d_ncmoe26_shared_mib.toFixed(1)} MiB (${facts.cliff_cause_label})`,
      key: `${cliff26.config}.pp_mean`,
      val: cliff26.pp_mean ?? 0,
    },
  ];

  return (
    <svg xmlns="http://www.w3.org/2000/svg" width={w} height={h} viewBox={`0 0 ${w} ${h}`}>
      <rect x={0} y={0} width={w} height={h} fill={c.bg} />
      <rect x={32} y={32} width={w - 64} height={h - 64} fill={c.bg} stroke={c.grid} strokeWidth={1} />

      <text x={64} y={94} fontFamily={fMono} fontSize={14} fill={c.accent} fontWeight={700}>
        EMPIRICAL MEASUREMENT STUDY | WINDOWS 11 | LLAMA.CPP {facts.llama_cpp_build}
      </text>
      <text x={64} y={142} fontFamily={fSans} fontSize={30} fontWeight={700} fill={c.text}>
        Dynamic Expert Caching vs Static Placement
      </text>
      <text x={64} y={180} fontFamily={fSans} fontSize={22} fontWeight={400} fill={c.text}>
        for Qwen3-30B-A3B (IQ3_XXS) on a GTX 1660 SUPER 6 GB
      </text>
      <text x={64} y={218} fontFamily={fSans} fontSize={16} fill={c.secondary}>
        One machine, one build, raw logs included. {facts.cpu} | {facts.ram_config}
      </text>

      <line x1={64} y1={250} x2={w - 64} y2={250} stroke={c.grid} strokeWidth={1} />

      {stats.map((st, idx) => {
        const bx = 64 + idx * 388;
        const bw = 368;
        return (
          <g key={st.key}>
            <rect x={bx} y={284} width={bw} height={210} fill={c.surface} stroke={c.grid} strokeWidth={1} />
            <text x={bx + 20} y={322} fontFamily={fSans} fontSize={14} fontWeight={600} fill={c.secondary}>
              {st.label}
            </text>
            <text
              x={bx + 20}
              y={384}
              fontFamily={fMono}
              fontSize={34}
              fontWeight={700}
              fill={c.accent}
              data-verify-key={st.key}
              data-verify-val={st.val.toFixed(4)}
            >
              {st.value}
            </text>
            <text x={bx + 20} y={448} fontFamily={fMono} fontSize={14} fill={c.text}>
              {st.sub}
            </text>
          </g>
        );
      })}

      <line x1={64} y1={542} x2={w - 64} y2={542} stroke={c.grid} strokeWidth={1} />
      <text x={64} y={576} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        Repository: moe-cache-gtx1660s-windows | Data: benchmarks/processed/summary.csv
      </text>
    </svg>
  );
}
