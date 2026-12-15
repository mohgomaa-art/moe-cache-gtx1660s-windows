import React from 'react';
import { SummaryRow, SystemFacts } from '../data.js';
import { FigureFrame } from '../components/Primitives.js';
import { THEME } from '../theme.js';

export function F2RuntimeMethod({
  facts,
  serverRuns,
}: {
  facts: SystemFacts;
  serverRuns: SummaryRow[];
}) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;

  const pinText = `${facts.pinned_mib.toFixed(0)} of ${facts.mmap_total_mib.toFixed(0)} MiB`;

  const workflowSteps = [
    {
      num: '1. Start & Load',
      line1: 'Spawn llama-server.exe with',
      line2: '--fit off; poll /v1/models',
    },
    {
      num: '2. Calibration',
      line1: 'Run 1 warmup turn (M1a/b warm)',
      line2: 'or skip directly (M1e cold)',
    },
    {
      num: '3. Measure',
      line1: 'Post fixed prompts (temp=0,',
      line2: 'seed=42) + 1 Hz nvidia-smi',
    },
    {
      num: '4. Archive Logs',
      line1: 'Save stderr slot timings,',
      line2: 'PageFile, VRAM, and JSON',
    },
    {
      num: '5. Teardown',
      line1: 'Terminate process cleanly',
      line2: 'before next fresh restart',
    },
  ];

  return (
    <FigureFrame
      title="Figure 2. Verified llama-server runtime placement and benchmark workflow"
      subtitle="Every component box reflects flags and log entries observed directly in raw stderr outputs"
      footer={`Source: benchmarks/processed/system_facts.json & benchmarks/processed/summary.csv | Verified configs: ${serverRuns.length} server series`}
    >
      {/* Upper Section: Verified Runtime Memory Architecture */}
      <text x={80} y={172} fontFamily={fSans} fontSize={18} fontWeight={700} fill={c.text}>
        A. Observed Runtime Placement (llama-server {facts.llama_cpp_build})
      </text>

      {/* Box 1: Model Load */}
      <rect x={80} y={196} width={350} height={240} fill={c.surface} stroke={c.text} strokeWidth={1} />
      <text x={100} y={230} fontFamily={fSans} fontSize={16} fontWeight={700} fill={c.text}>
        1. Model Load (mmap)
      </text>
      <text x={100} y={262} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        -m {facts.model_layers} layers IQ3_XXS
      </text>
      <text
        x={100}
        y={292}
        fontFamily={fMono}
        fontSize={14}
        fill={c.accent}
        data-verify-key="facts.pinned_mib"
        data-verify-val={facts.pinned_mib.toFixed(4)}
      >
        pin: {pinText} pinned
      </text>
      <text x={100} y={322} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        -t {facts.cpu_cores} (ggml-cpu-icelake)
      </text>
      <text x={100} y={352} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        --fit off -ngl 99
      </text>
      <text x={100} y={392} fontFamily={fSans} fontSize={14} fill={c.text}>
        Remaining mmap weights stream unpinned
      </text>

      {/* Arrow 1->2 */}
      <line x1={430} y1={316} x2={490} y2={316} stroke={c.text} strokeWidth={1.5} />
      <polygon points="490,316 478,310 478,322" fill={c.text} />

      {/* Box 2: CPU-Resident Experts */}
      <rect x={490} y={196} width={370} height={240} fill={c.surface} stroke={c.text} strokeWidth={1} />
      <text x={510} y={230} fontFamily={fSans} fontSize={16} fontWeight={700} fill={c.text}>
        2. CPU-Resident Experts
      </text>
      <text x={510} y={262} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        --cpu-moe or --n-cpu-moe N
      </text>
      <text x={510} y={292} fontFamily={fMono} fontSize={14} fill={c.text}>
        Host DDR4 holds routed experts
      </text>
      <text x={510} y={322} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        --moe-cache-cpu-share 0.95
      </text>
      <text x={510} y={358} fontFamily={fSans} fontSize={14} fill={c.text}>
        95% of cache-full misses run on CPU
      </text>
      <text x={510} y={386} fontFamily={fSans} fontSize={14} fill={c.secondary}>
        Avoids constant PCIe upload churn
      </text>

      {/* Arrow 2->3 */}
      <line x1={860} y1={316} x2={920} y2={316} stroke={c.accent} strokeWidth={1.5} />
      <polygon points="920,316 908,310 908,322" fill={c.accent} />

      {/* Box 3: GPU Expert Cache + KV Cache */}
      <rect x={920} y={196} width={400} height={240} fill={c.accentSoft} stroke={c.accent} strokeWidth={1.5} />
      <text x={940} y={230} fontFamily={fSans} fontSize={16} fontWeight={700} fill={c.accent}>
        3. GPU Cache + KV VRAM
      </text>
      <text x={940} y={262} fontFamily={fMono} fontSize={14} fill={c.text}>
        --moe-cache-mib 1536 | 3072 | 3584
      </text>
      <text x={940} y={292} fontFamily={fMono} fontSize={14} fill={c.text}>
        -ctk q8_0 -ctv q8_0 -fa on
      </text>
      <text x={940} y={322} fontFamily={fMono} fontSize={14} fill={c.text}>
        -c 8192 | 16384  -b 512 -ub 256
      </text>
      <text x={940} y={358} fontFamily={fSans} fontSize={14} fill={c.text}>
        Hot experts cached in dedicated VRAM;
      </text>
      <text x={940} y={386} fontFamily={fSans} fontSize={14} fill={c.text}>
        attention and KV stay on GTX 1660 SUPER
      </text>

      {/* Arrow 3->4 */}
      <line x1={1320} y1={316} x2={1380} y2={316} stroke={c.text} strokeWidth={1.5} />
      <polygon points="1380,316 1368,310 1368,322" fill={c.text} />

      {/* Box 4: llama-server API */}
      <rect x={1380} y={196} width={340} height={240} fill={c.surface} stroke={c.text} strokeWidth={1} />
      <text x={1400} y={230} fontFamily={fSans} fontSize={16} fontWeight={700} fill={c.text}>
        4. llama-server Endpoint
      </text>
      <text x={1400} y={262} fontFamily={fMono} fontSize={14} fill={c.text}>
        http://127.0.0.1:8080  (-np 1)
      </text>
      <text x={1400} y={292} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        POST /v1/chat/completions
      </text>
      <text x={1400} y={322} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        GET /v1/models readiness probe
      </text>
      <text x={1400} y={358} fontFamily={fSans} fontSize={14} fill={c.text}>
        Emits slot print_timing and cache_n
      </text>
      <text x={1400} y={386} fontFamily={fSans} fontSize={14} fill={c.secondary}>
        Single-slot isolation (-np 1)
      </text>

      {/* Horizontal divider */}
      <line x1={80} y1={490} x2={1720} y2={490} stroke={c.grid} strokeWidth={1} />

      {/* Lower Section: Verified Benchmark Workflow */}
      <text x={80} y={538} fontFamily={fSans} fontSize={18} fontWeight={700} fill={c.text}>
        B. Controlled Measurement Protocol per Trial
      </text>

      {workflowSteps.map((step, idx) => {
        const boxW = 304;
        const gap = 30;
        const bx = 80 + idx * (boxW + gap);
        const by = 576;
        return (
          <g key={step.num}>
            <rect x={bx} y={by} width={boxW} height={190} fill={c.bg} stroke={idx === 2 ? c.accent : c.text} strokeWidth={idx === 2 ? 1.5 : 1} />
            <text x={bx + 18} y={by + 36} fontFamily={fSans} fontSize={16} fontWeight={700} fill={idx === 2 ? c.accent : c.text}>
              {step.num}
            </text>
            <line x1={bx + 18} y1={by + 52} x2={bx + boxW - 18} y2={by + 52} stroke={c.grid} strokeWidth={1} />
            <text x={bx + 18} y={by + 86} fontFamily={fSans} fontSize={14} fill={c.text}>
              {step.line1}
            </text>
            <text x={bx + 18} y={by + 112} fontFamily={fSans} fontSize={14} fill={c.text}>
              {step.line2}
            </text>
            {idx < workflowSteps.length - 1 ? (
              <g>
                <line x1={bx + boxW} y1={by + 95} x2={bx + boxW + gap} y2={by + 95} stroke={c.text} strokeWidth={1.5} />
                <polygon
                  points={`${bx + boxW + gap},${by + 95} ${bx + boxW + gap - 10},${by + 89} ${bx + boxW + gap - 10},${by + 101}`}
                  fill={c.text}
                />
              </g>
            ) : null}
          </g>
        );
      })}

      {/* Bottom Verification Notes */}
      <rect x={80} y={820} width={1640} height={140} fill={c.surface} stroke={c.grid} strokeWidth={1} />
      <text x={104} y={854} fontFamily={fSans} fontSize={15} fontWeight={700} fill={c.text}>
        Telemetry &amp; Isolation Invariants Verified in Raw Logs
      </text>
      <text x={104} y={886} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        1. Pre/post Win32_OperatingSystem FreeRAM + Win32_PageFileUsage recorded alongside 1 Hz nvidia-smi peak VRAM/temp in Session 2.
      </text>
      <text x={104} y={914} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        2. M1d cliff trials sample per-process Dedicated &amp; Shared GPU memory via Windows typeperf at 1 Hz.
      </text>
      <text x={104} y={942} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        3. Distinct system message during warmup ensures cache_n &lt;= 1 on M1e prompt evaluation (zero full-prompt KV hits).
      </text>
    </FigureFrame>
  );
}
