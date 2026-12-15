import React from 'react';
import { THEME } from '../theme.js';

export interface FigureFrameProps {
  width?: number;
  height?: number;
  title: string;
  subtitle?: string;
  footer: string;
  children: React.ReactNode;
}

export function FigureFrame({
  width = THEME.width,
  height = THEME.height,
  title,
  subtitle,
  footer,
  children,
}: FigureFrameProps) {
  const m = THEME.margin;
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width={width}
      height={height}
      viewBox={`0 0 ${width} ${height}`}
    >
      <rect x={0} y={0} width={width} height={height} fill={THEME.colors.bg} />
      <text
        x={m}
        y={m + 22}
        fontFamily={THEME.fonts.sans}
        fontSize={26}
        fontWeight={700}
        fill={THEME.colors.text}
      >
        {title}
      </text>
      {subtitle ? (
        <text
          x={m}
          y={m + 50}
          fontFamily={THEME.fonts.sans}
          fontSize={16}
          fontWeight={400}
          fill={THEME.colors.secondary}
        >
          {subtitle}
        </text>
      ) : null}
      <line
        x1={m}
        y1={m + 68}
        x2={width - m}
        y2={m + 68}
        stroke={THEME.colors.grid}
        strokeWidth={1}
      />
      {children}
      <Caption x={m} y={height - 28} width={width - 2 * m} text={footer} />
    </svg>
  );
}

export function Caption({
  x,
  y,
  width,
  text,
}: {
  x: number;
  y: number;
  width: number;
  text: string;
}) {
  return (
    <g>
      <line x1={x} y1={y - 24} x2={x + width} y2={y - 24} stroke={THEME.colors.grid} strokeWidth={1} />
      <text
        x={x}
        y={y}
        fontFamily={THEME.fonts.mono}
        fontSize={14}
        fill={THEME.colors.secondary}
      >
        {text}
      </text>
    </g>
  );
}

export function Grid({
  x,
  y,
  width,
  height,
  yTicks,
  xTicks = [],
}: {
  x: number;
  y: number;
  width: number;
  height: number;
  yTicks: number[];
  xTicks?: number[];
}) {
  return (
    <g>
      {yTicks.map((py, idx) => (
        <line
          key={`yg-${idx}`}
          x1={x}
          y1={py}
          x2={x + width}
          y2={py}
          stroke={THEME.colors.grid}
          strokeWidth={1}
        />
      ))}
      {xTicks.map((px, idx) => (
        <line
          key={`xg-${idx}`}
          x1={px}
          y1={y}
          x2={px}
          y2={y + height}
          stroke={THEME.colors.grid}
          strokeWidth={1}
        />
      ))}
    </g>
  );
}

export function Axis({
  x,
  y,
  width,
  height,
  yTicks,
  xTicks,
  yLabel,
  xLabel,
}: {
  x: number;
  y: number;
  width: number;
  height: number;
  yTicks: { pos: number; label: string }[];
  xTicks: { pos: number; label: string }[];
  yLabel?: string;
  xLabel?: string;
}) {
  return (
    <g>
      <line x1={x} y1={y} x2={x} y2={y + height} stroke={THEME.colors.text} strokeWidth={1} />
      <line x1={x} y1={y + height} x2={x + width} y2={y + height} stroke={THEME.colors.text} strokeWidth={1} />
      {yTicks.map((t, i) => (
        <g key={`yt-${i}`}>
          <line x1={x - 5} y1={t.pos} x2={x} y2={t.pos} stroke={THEME.colors.text} strokeWidth={1} />
          <text
            x={x - 10}
            y={t.pos + 5}
            textAnchor="end"
            fontFamily={THEME.fonts.mono}
            fontSize={14}
            fill={THEME.colors.secondary}
          >
            {t.label}
          </text>
        </g>
      ))}
      {xTicks.map((t, i) => (
        <g key={`xt-${i}`}>
          <line
            x1={t.pos}
            y1={y + height}
            x2={t.pos}
            y2={y + height + 5}
            stroke={THEME.colors.text}
            strokeWidth={1}
          />
          <text
            x={t.pos}
            y={y + height + 24}
            textAnchor="middle"
            fontFamily={THEME.fonts.mono}
            fontSize={14}
            fill={THEME.colors.secondary}
          >
            {t.label}
          </text>
        </g>
      ))}
      {yLabel ? (
        <text
          x={x - 44}
          y={y - 14}
          textAnchor="start"
          fontFamily={THEME.fonts.sans}
          fontSize={14}
          fontWeight={600}
          fill={THEME.colors.text}
        >
          {yLabel}
        </text>
      ) : null}
      {xLabel ? (
        <text
          x={x + width / 2}
          y={y + height + 50}
          textAnchor="middle"
          fontFamily={THEME.fonts.sans}
          fontSize={14}
          fontWeight={600}
          fill={THEME.colors.text}
        >
          {xLabel}
        </text>
      ) : null}
    </g>
  );
}

export function Bar({
  x,
  y,
  width,
  height,
  fill = THEME.colors.accent,
  stroke,
  dataKey,
  dataVal,
}: {
  x: number;
  y: number;
  width: number;
  height: number;
  fill?: string;
  stroke?: string;
  dataKey?: string;
  dataVal?: number;
}) {
  return (
    <rect
      x={x}
      y={y}
      width={Math.max(0, width)}
      height={Math.max(0, height)}
      fill={fill}
      stroke={stroke ?? 'none'}
      strokeWidth={stroke ? 1 : 0}
      data-verify-key={dataKey}
      data-verify-val={dataVal !== undefined ? dataVal.toFixed(4) : undefined}
    />
  );
}

export function ErrorBar({
  cx,
  cy,
  yMin,
  yMax,
  capWidth = 8,
  color = THEME.colors.text,
  horizontal = false,
  xMin,
  xMax,
}: {
  cx: number;
  cy: number;
  yMin?: number;
  yMax?: number;
  capWidth?: number;
  color?: string;
  horizontal?: boolean;
  xMin?: number;
  xMax?: number;
}) {
  if (horizontal && xMin !== undefined && xMax !== undefined) {
    return (
      <g stroke={color} strokeWidth={1.2}>
        <line x1={xMin} y1={cy} x2={xMax} y2={cy} />
        <line x1={xMin} y1={cy - capWidth / 2} x2={xMin} y2={cy + capWidth / 2} />
        <line x1={xMax} y1={cy - capWidth / 2} x2={xMax} y2={cy + capWidth / 2} />
      </g>
    );
  }
  if (yMin === undefined || yMax === undefined) return null;
  return (
    <g stroke={color} strokeWidth={1.2}>
      <line x1={cx} y1={yMin} x2={cx} y2={yMax} />
      <line x1={cx - capWidth / 2} y1={yMin} x2={cx + capWidth / 2} y2={yMin} />
      <line x1={cx - capWidth / 2} y1={yMax} x2={cx + capWidth / 2} y2={yMax} />
    </g>
  );
}

export function Line({
  points,
  color = THEME.colors.accent,
  dashed = false,
  strokeWidth = 2,
}: {
  points: { x: number; y: number }[];
  color?: string;
  dashed?: boolean;
  strokeWidth?: number;
}) {
  if (points.length < 2) return null;
  const ptStr = points.map((p) => `${p.x.toFixed(2)},${p.y.toFixed(2)}`).join(' ');
  return (
    <polyline
      fill="none"
      stroke={color}
      strokeWidth={strokeWidth}
      strokeDasharray={dashed ? '7 5' : undefined}
      points={ptStr}
    />
  );
}

export function Annotation({
  x1,
  y1,
  x2,
  y2,
  label,
  sublabel,
  color = THEME.colors.text,
  anchor = 'start',
}: {
  x1: number;
  y1: number;
  x2: number;
  y2: number;
  label: string;
  sublabel?: string;
  color?: string;
  anchor?: 'start' | 'end' | 'middle';
}) {
  return (
    <g>
      <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={color} strokeWidth={1.2} />
      <circle cx={x1} cy={y1} r={3.5} fill={color} />
      <text
        x={x2 + (anchor === 'start' ? 6 : anchor === 'end' ? -6 : 0)}
        y={y2 - 2}
        textAnchor={anchor}
        fontFamily={THEME.fonts.sans}
        fontSize={14}
        fontWeight={600}
        fill={color}
      >
        {label}
      </text>
      {sublabel ? (
        <text
          x={x2 + (anchor === 'start' ? 6 : anchor === 'end' ? -6 : 0)}
          y={y2 + 18}
          textAnchor={anchor}
          fontFamily={THEME.fonts.mono}
          fontSize={14}
          fill={color}
        >
          {sublabel}
        </text>
      ) : null}
    </g>
  );
}
