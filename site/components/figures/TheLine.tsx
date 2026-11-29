"use client";
// D4, the line between useful AI and the path to superintelligence, as something to move: a holding
// is weapons-grade when its breakout time is shorter than the margin times the regime's guaranteed
// time to detect and respond.
import { useId, useRef, useState } from "react";
import { weaponsGrade } from "@/lib/detection";
import { useWidth } from "./useWidth";

const SPAN = 60; // months shown
const H = 150;
const PAD = { l: 12, r: 12 };

function Slider(p: {
  label: string;
  unit: string;
  min: number;
  max: number;
  step: number;
  value: number;
  set: (v: number) => void;
}) {
  const id = useId();
  return (
    <div className="figure-controls">
      <label htmlFor={id}>{p.label}</label>
      <input
        id={id}
        type="range"
        min={p.min}
        max={p.max}
        step={p.step}
        value={p.value}
        onChange={(e) => p.set(Number(e.target.value))}
        aria-valuetext={`${p.value} ${p.unit}`}
      />
      <output htmlFor={id} className="mono">
        {p.value} {p.unit}
      </output>
    </div>
  );
}

export function TheLine() {
  const box = useRef<SVGSVGElement>(null);
  const W = useWidth(box, 640);
  const [breakout, setBreakout] = useState(30);
  const [response, setResponse] = useState(6);
  const [margin, setMargin] = useState(2);
  const window_ = margin * response;
  const bad = weaponsGrade(breakout, response, margin);
  const x = (m: number) => PAD.l + (Math.min(m, SPAN) / SPAN) * (W - PAD.l - PAD.r);
  const head = bad ? "Weapons-grade." : "Useful AI.";
  const body = bad
    ? `A breakout of ${breakout} months beats the ${window_}-month window the regime needs to detect and respond with its margin.`
    : `A breakout of ${breakout} months is longer than the ${window_}-month window, so the regime would see it and respond in time. It may keep improving through the metered gates.`;
  const verdict = `${head} ${body}`;
  return (
    <figure className={`figure line ${bad ? "is-critical" : "is-sub"}`}>
      <Slider
        label="Breakout time"
        unit="months"
        min={1}
        max={SPAN}
        step={1}
        value={breakout}
        set={setBreakout}
      />
      <Slider
        label="Detect and respond"
        unit="months"
        min={1}
        max={24}
        step={1}
        value={response}
        set={setResponse}
      />
      <Slider
        label="Safety margin"
        unit="x"
        min={1}
        max={4}
        step={0.5}
        value={margin}
        set={setMargin}
      />
      <svg ref={box} viewBox={`0 0 ${W} ${H}`} role="img" aria-label={verdict}>
        {/* Breakouts shorter than the window are weapons-grade; longer ones are useful AI. */}
        <rect className="zone zone-weapons" x={x(0)} y={40} width={x(window_) - x(0)} height={52} />
        <rect
          className="zone zone-useful"
          x={x(window_)}
          y={40}
          width={Math.max(0, x(SPAN) - x(window_))}
          height={52}
        />
        <text className="zone-label" x={x(0)} y={32}>
          weapons-grade: under {window_} mo
        </text>
        {window_ < SPAN * 0.8 && (
          <text className="zone-label zone-label-useful" x={x(SPAN)} y={32} textAnchor="end">
            useful AI
          </text>
        )}
        <line className="axis" x1={x(0)} x2={x(SPAN)} y1={104} y2={104} />
        {[0, 12, 24, 36, 48, 60].map((t) => (
          <g key={t}>
            <line className="axis" x1={x(t)} x2={x(t)} y1={104} y2={109} />
            <text
              className="tick"
              x={x(t)}
              y={124}
              textAnchor={t === 0 ? "start" : t === SPAN ? "end" : "middle"}
            >
              {t}
            </text>
          </g>
        ))}
        <text className="tick" x={x(SPAN / 2)} y={144} textAnchor="middle">
          months
        </text>
        <line className="breakout" x1={x(breakout)} x2={x(breakout)} y1={36} y2={104} />
        <circle className="breakout-dot" cx={x(breakout)} cy={66} r={5} />
        <text
          className="breakout-label"
          x={x(breakout) + (breakout > SPAN * 0.7 ? -9 : 9)}
          y={70}
          textAnchor={breakout > SPAN * 0.7 ? "end" : "start"}
        >
          breakout {breakout} mo
        </text>
      </svg>
      <figcaption>
        <strong className="state">{head}</strong> {body}{" "}
        <span className="muted">
          The positions are for illustration, not any party&apos;s: the work can evaluate the line
          today only on the declared path, with illustrative inputs.
        </span>
      </figcaption>
    </figure>
  );
}
