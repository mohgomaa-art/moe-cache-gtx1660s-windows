import React from 'react';
import { SystemFacts } from '../data.js';
import { FigureFrame } from '../components/Primitives.js';
import { THEME } from '../theme.js';

export function F1Hardware({ facts }: { facts: SystemFacts }) {
  const c = THEME.colors;
  const fSans = THEME.fonts.sans;
  const fMono = THEME.fonts.mono;

  const modelGiB = (facts.model_bytes / (1024 ** 3)).toFixed(2);
  const vramGiB = (facts.vram_total_mib / 1024).toFixed(2);

  return (
    <FigureFrame
      title="Figure 1. Test workstation physical memory hierarchy and PCIe interconnect"
      subtitle="Dedicated 6144 MiB GDDR6 VRAM sits across PCIe 3.0 x16, separate from 15.84 GiB DDR4 host memory"
      footer={`Source: benchmarks/processed/system_facts.json | Build: llama.cpp ${facts.llama_cpp_build} (${facts.cuda_runtime}) | Driver ${facts.nvidia_driver}`}
    >
      {/* Host Machine Boundary */}
      <rect x={80} y={170} width={860} height={760} fill={c.surface} stroke={c.text} strokeWidth={1} />
      <text x={104} y={206} fontFamily={fSans} fontSize={18} fontWeight={700} fill={c.text}>
        Host Motherboard Domain ({facts.motherboard})
      </text>

      {/* CPU Block */}
      <rect x={112} y={238} width={380} height={190} fill={c.bg} stroke={c.accent} strokeWidth={1.5} />
      <text x={132} y={272} fontFamily={fSans} fontSize={17} fontWeight={700} fill={c.accent}>
        CPU: {facts.cpu}
      </text>
      <text x={132} y={304} fontFamily={fMono} fontSize={14} fill={c.text}>
        {facts.cpu_cores} cores / {facts.cpu_threads} threads
      </text>
      <text x={132} y={332} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        ISA: {facts.cpu_isa.slice(0, 2).join(', ')}
      </text>
      <text x={132} y={360} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        Backend: {facts.cpu_isa[2]}
      </text>
      <text x={132} y={396} fontFamily={fSans} fontSize={14} fill={c.text}>
        Executes offloaded CPU-resident experts
      </text>

      {/* Host System RAM Block */}
      <rect x={530} y={238} width={380} height={270} fill={c.bg} stroke={c.text} strokeWidth={1.5} />
      <text x={550} y={272} fontFamily={fSans} fontSize={17} fontWeight={700} fill={c.text}>
        System RAM (Host DDR4)
      </text>
      <text
        x={550}
        y={304}
        fontFamily={fMono}
        fontSize={14}
        fill={c.accent}
        data-verify-key="facts.ram_gb_usable"
        data-verify-val={facts.ram_gb_usable.toFixed(4)}
      >
        {facts.ram_gb_usable.toFixed(2)} GiB OS-usable ({facts.ram_gb_nominal} GB nominal)
      </text>
      <text x={550} y={332} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        {facts.ram_config}
      </text>
      <text x={550} y={360} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        Modules: {facts.ram_module}
      </text>
      <line x1={550} y1={384} x2={890} y2={384} stroke={c.grid} strokeWidth={1} />
      <text x={550} y={414} fontFamily={fMono} fontSize={14} fill={c.text}>
        Pinned mmap region: {facts.pinned_mib.toFixed(0)} MiB
      </text>
      <text x={550} y={442} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        Total model mmap: {facts.mmap_total_mib.toFixed(0)} MiB
      </text>
      <text x={550} y={474} fontFamily={fSans} fontSize={14} fill={c.secondary}>
        Physically separate from GPU VRAM
      </text>

      {/* Dual channel link CPU <-> RAM */}
      <line x1={492} y1={325} x2={530} y2={325} stroke={c.text} strokeWidth={1.5} />

      {/* SSD Storage Block */}
      <rect x={112} y={568} width={798} height={210} fill={c.bg} stroke={c.text} strokeWidth={1} />
      <text x={132} y={604} fontFamily={fSans} fontSize={17} fontWeight={700} fill={c.text}>
        Local Storage: {facts.ssd_drive}
      </text>
      <text x={132} y={638} fontFamily={fMono} fontSize={14} fill={c.text}>
        Model file: {facts.model_name}
      </text>
      <text
        x={132}
        y={668}
        fontFamily={fMono}
        fontSize={14}
        fill={c.secondary}
        data-verify-key="facts.model_bytes"
        data-verify-val={facts.model_bytes.toFixed(4)}
      >
        Size: {facts.model_bytes.toLocaleString('en-US')} bytes ({modelGiB} GiB) | {facts.model_params_b}B total / {facts.model_active_b}B active | {facts.model_layers} layers
      </text>
      <text x={132} y={698} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        SHA-256: {facts.model_sha256}
      </text>
      <text x={132} y={740} fontFamily={fSans} fontSize={14} fill={c.text}>
        OS page cache faults from SSD into System RAM on cold start
      </text>

      {/* Vertical link RAM <-> SSD */}
      <line x1={720} y1={508} x2={720} y2={568} stroke={c.text} strokeWidth={1.5} />
      <text x={734} y={544} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        mmap demand paging
      </text>

      {/* Physical Bus Separation Gap + PCIe Link */}
      <line x1={940} y1={372} x2={1140} y2={372} stroke={c.accent} strokeWidth={2} />
      <polygon points="1140,372 1128,366 1128,378" fill={c.accent} />
      <polygon points="940,372 952,366 952,378" fill={c.accent} />
      <text x={1040} y={350} textAnchor="middle" fontFamily={fMono} fontSize={15} fontWeight={700} fill={c.accent}>
        {facts.pcie_link}
      </text>
      <text x={1040} y={404} textAnchor="middle" fontFamily={fSans} fontSize={14} fill={c.secondary}>
        Explicit host-to-device
      </text>
      <text x={1040} y={426} textAnchor="middle" fontFamily={fSans} fontSize={14} fill={c.secondary}>
        expert cache transfers
      </text>

      {/* Isolated GPU Boundary */}
      <rect x={1140} y={170} width={580} height={760} fill={c.surface} stroke={c.accent} strokeWidth={1.5} />
      <text x={1168} y={206} fontFamily={fSans} fontSize={18} fontWeight={700} fill={c.accent}>
        Discrete GPU Domain
      </text>
      <text x={1168} y={234} fontFamily={fMono} fontSize={14} fill={c.text}>
        {facts.gpu}
      </text>
      <text x={1168} y={260} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        {facts.gpu_arch}
      </text>

      {/* Dedicated VRAM Box inside GPU */}
      <rect x={1168} y={294} width={524} height={420} fill={c.bg} stroke={c.accent} strokeWidth={1.5} />
      <text x={1192} y={330} fontFamily={fSans} fontSize={17} fontWeight={700} fill={c.accent}>
        Dedicated GDDR6 VRAM (On-Card)
      </text>
      <text
        x={1192}
        y={362}
        fontFamily={fMono}
        fontSize={15}
        fontWeight={700}
        fill={c.text}
        data-verify-key="facts.vram_total_mib"
        data-verify-val={facts.vram_total_mib.toFixed(4)}
      >
        {facts.vram_total_mib} MiB total ({vramGiB} GiB; {facts.vram_cuda_mib} MiB CUDA)
      </text>
      <line x1={1192} y1={386} x2={1668} y2={386} stroke={c.grid} strokeWidth={1} />
      <text x={1192} y={420} fontFamily={fSans} fontSize={14} fill={c.text}>
        Resident partitions during --cpu-moe + cache:
      </text>
      <text x={1208} y={454} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        1. Attention, embeddings, norms, shared ops
      </text>
      <text x={1208} y={484} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        2. Quantized KV cache (-ctk q8_0 -ctv q8_0)
      </text>
      <text x={1208} y={514} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        3. Dynamic MoE cache (--moe-cache-mib N)
      </text>
      <text x={1208} y={544} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        4. WDDM display & CUDA workspace buffer
      </text>
      <rect x={1192} y={584} width={476} height={96} fill={c.accentSoft} stroke={c.accent} strokeWidth={1} />
      <text x={1210} y={616} fontFamily={fSans} fontSize={14} fontWeight={600} fill={c.text}>
        WDDM Isolation Note
      </text>
      <text x={1210} y={642} fontFamily={fSans} fontSize={14} fill={c.text}>
        If allocations exceed physical VRAM headroom, Windows WDDM
      </text>
      <text x={1210} y={664} fontFamily={fSans} fontSize={14} fill={c.text}>
        may share host DDR4 across PCIe (monitored via typeperf).
      </text>

      {/* Bottom host notes */}
      <text x={112} y={842} fontFamily={fMono} fontSize={14} fill={c.secondary}>
        OS: {facts.os} | Driver: {facts.nvidia_driver} | Build: llama.cpp {facts.llama_cpp_build} ({facts.llama_cpp_commit})
      </text>
      <text x={112} y={874} fontFamily={fSans} fontSize={14} fill={c.secondary}>
        One machine only; single-system hardware topology documented for reproducibility.
      </text>
    </FigureFrame>
  );
}
