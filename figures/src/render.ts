import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Resvg } from '@resvg/resvg-js';
import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { loadH7Replay, loadOptimizationAB, loadRuns, loadS4Comparisons, loadS4Summary, loadSummary, loadSystemFacts } from './data.js';
import { F8BeforeAfterOptimization } from './components/F8BeforeAfterOptimization.js';
import { F1Hardware } from './components/F1Hardware.js';
import { F2RuntimeMethod } from './components/F2RuntimeMethod.js';
import { F3DecodeThroughput } from './components/F3DecodeThroughput.js';
import { F4NcmoeSweep } from './components/F4NcmoeSweep.js';
import { F5CacheSweep } from './components/F5CacheSweep.js';
import { F6VramHeadroom } from './components/F6VramHeadroom.js';
import { F7ContextColdWarm } from './components/F7ContextColdWarm.js';
import { F9CacheSaturation } from './components/F9CacheSaturation.js';
import { F10ContextSharePower } from './components/F10ContextSharePower.js';
import { SocialPreview } from './components/SocialPreview.js';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FIGURES_ROOT = path.resolve(HERE, '..');
const FONTS_DIR = path.join(HERE, 'fonts');
const SVG_DIR = path.join(FIGURES_ROOT, 'svg');
const PNG_DIR = path.join(FIGURES_ROOT, 'png');

function main() {
  fs.mkdirSync(SVG_DIR, { recursive: true });
  fs.mkdirSync(PNG_DIR, { recursive: true });

  const fontFiles = fs
    .readdirSync(FONTS_DIR)
    .filter((f) => f.endsWith('.ttf'))
    .sort()
    .map((f) => path.join(FONTS_DIR, f));

  if (fontFiles.length < 4) {
    throw new Error(`Expected bundled TTF fonts in ${FONTS_DIR}, found ${fontFiles.length}`);
  }

  const summary = loadSummary();
  const runs = loadRuns();
  const facts = loadSystemFacts();
  const optRows = loadOptimizationAB();
  const s4Summary = loadS4Summary();
  const h7Replay = loadH7Replay();
  const s4Comp = loadS4Comparisons();
  const serverRuns = summary.filter((r) => r.source === 'server');

  const specs: { name: string; element: React.ReactElement }[] = [
    { name: 'f1-hardware', element: React.createElement(F1Hardware, { facts }) },
    { name: 'f2-runtime-method', element: React.createElement(F2RuntimeMethod, { facts, serverRuns }) },
    { name: 'f3-decode-throughput', element: React.createElement(F3DecodeThroughput, { summary }) },
    { name: 'f4-ncmoe-sweep', element: React.createElement(F4NcmoeSweep, { summary, facts }) },
    { name: 'f5-cache-sweep', element: React.createElement(F5CacheSweep, { summary }) },
    { name: 'f6-vram-headroom', element: React.createElement(F6VramHeadroom, { summary, facts }) },
    { name: 'f7-context-and-cold-warm', element: React.createElement(F7ContextColdWarm, { summary, runs }) },
    { name: 'f8-before-after-optimization', element: React.createElement(F8BeforeAfterOptimization, { optRows }) },
    { name: 'f9-cache-saturation-and-replay', element: React.createElement(F9CacheSaturation, { s4Summary, h7Replay, s4Comp }) },
    { name: 'f10-context-share-power-pcie', element: React.createElement(F10ContextSharePower, { s4Summary, s4Comp }) },
    { name: 'social-preview', element: React.createElement(SocialPreview, { summary, facts }) },
  ];

  for (const spec of specs) {
    const svg = '<?xml version="1.0" encoding="UTF-8"?>\n' + renderToStaticMarkup(spec.element);
    const svgPath = path.join(SVG_DIR, `${spec.name}.svg`);
    const pngPath = path.join(PNG_DIR, `${spec.name}.png`);

    fs.writeFileSync(svgPath, svg, 'utf8');

    const resvg = new Resvg(svg, {
      fitTo: { mode: 'original' },
      font: {
        loadSystemFonts: false,
        fontFiles,
        defaultFontFamily: 'Inter',
        sansSerifFamily: 'Inter',
        monospaceFamily: 'JetBrains Mono',
      },
    });
    const rendered = resvg.render();
    const pngBuffer = rendered.asPng();
    fs.writeFileSync(pngPath, pngBuffer);
    console.log(`Rendered ${spec.name}: ${rendered.width}x${rendered.height} (${pngBuffer.length} B)`);
  }
}

main();
