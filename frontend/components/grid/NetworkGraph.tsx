import type { LineStatus } from "@/lib/types";
import { loading } from "@/lib/format";

type Bus = {
  id: string;
  label: string;
  x: number;
  y: number;
  role: string;
  labelX: number;
  labelY: number;
  labelWidth: number;
};

type Circuit = {
  id: string;
  from: string;
  to: string;
  d: string;
  labelX: number;
  labelY: number;
  labelWidth?: number;
};

const buses: Bus[] = [
  { id: "North Intertie", label: "North Intertie", x: 180, y: 128, role: "Import / wind corridor", labelX: 92, labelY: 154, labelWidth: 142 },
  { id: "Tucherpark Corridor", label: "Tucherpark", x: 410, y: 270, role: "AI Factory corridor", labelX: 315, labelY: 296, labelWidth: 144 },
  { id: "East Ring", label: "East Ring", x: 760, y: 142, role: "Meshed urban ring", labelX: 700, labelY: 168, labelWidth: 132 },
  { id: "Munich South", label: "Munich South", x: 790, y: 386, role: "EV charging corridor", labelX: 720, labelY: 414, labelWidth: 150 },
  { id: "AI Factory Connection", label: "AI Factory", x: 548, y: 424, role: "42 MW baseload", labelX: 470, labelY: 452, labelWidth: 142 },
  { id: "EV Charging Corridor", label: "EV Rollout", x: 178, y: 405, role: "10,000 chargers", labelX: 82, labelY: 432, labelWidth: 142 }
];

const circuits: Circuit[] = [
  { id: "line_17", from: "Tucherpark Corridor", to: "North Intertie", d: "M 410 270 C 335 230 270 180 180 128", labelX: 286, labelY: 201 },
  { id: "line_10", from: "Tucherpark Corridor", to: "Munich South", d: "M 410 270 C 520 306 660 356 790 386", labelX: 632, labelY: 343 },
  { id: "line_9", from: "East Ring", to: "Tucherpark Corridor", d: "M 760 142 C 660 177 535 225 410 270", labelX: 610, labelY: 205 },
  { id: "transformer_T3", from: "Tucherpark Corridor", to: "AI Factory Connection", d: "M 410 270 C 468 318 515 370 548 424", labelX: 480, labelY: 355, labelWidth: 118 },
  { id: "feeder_S4", from: "Munich South", to: "EV Charging Corridor", d: "M 790 386 C 620 488 365 495 178 405", labelX: 372, labelY: 470 }
];

const supportTies = [
  { d: "M 548 424 C 520 374 468 322 410 270", label: "AI load flexibility", x: 575, y: 338 },
  { d: "M 178 405 C 235 362 315 310 410 270", label: "smart EV shift", x: 252, y: 340 }
];

function toneFor(status: string) {
  if (status === "critical") return { stroke: "#ff5b6b", fill: "#ff5b6b", glow: "drop-shadow(0 0 8px rgba(255,91,107,0.55))" };
  if (status === "watch" || status === "warning") return { stroke: "#f6b84b", fill: "#f6b84b", glow: "drop-shadow(0 0 7px rgba(246,184,75,0.42))" };
  return { stroke: "#54f2a4", fill: "#54f2a4", glow: "drop-shadow(0 0 7px rgba(84,242,164,0.35))" };
}

function busTone(busId: string, lines: LineStatus[]) {
  const linked = lines.filter((line) => line.from === busId || line.to === busId);
  if (linked.some((line) => line.status === "critical")) return "#ff5b6b";
  if (linked.some((line) => line.status === "watch" || line.status === "warning")) return "#f6b84b";
  return "#54f2a4";
}

export function NetworkGraph({ lines }: { lines: LineStatus[] }) {
  const byId = new Map(lines.map((line) => [line.id, line]));
  const criticalCount = lines.filter((line) => line.status === "critical").length;
  const maxLoading = Math.max(...lines.map((line) => line.loading));

  return (
    <div className="panel self-start overflow-hidden rounded-lg p-4">
      <div className="mb-4 flex flex-col justify-between gap-3 md:flex-row md:items-start">
        <div>
          <div className="font-semibold text-white">Grid Network View</div>
          <div className="tiny-label">Single-line topology with live corridor loading</div>
        </div>
        <div className="grid grid-cols-3 gap-2 text-[0.68rem] uppercase text-slate-400">
          <div className="flex items-center gap-1.5"><span className="h-2 w-5 rounded-full bg-red" /> Critical</div>
          <div className="flex items-center gap-1.5"><span className="h-2 w-5 rounded-full bg-amber" /> Watch</div>
          <div className="flex items-center gap-1.5"><span className="h-2 w-5 rounded-full bg-green" /> Stable</div>
        </div>
      </div>

      <div className="rounded-lg border border-white/10 bg-black/18 p-3">
        <svg className="aspect-[12/7] w-full" viewBox="0 0 960 560" role="img" aria-label="GridGuardian single-line grid topology">
          <defs>
            <marker id="flow-arrow" markerHeight="7" markerWidth="7" orient="auto" refX="6" refY="3.5">
              <path d="M 0 0 L 7 3.5 L 0 7 z" fill="#9fb3bd" opacity="0.85" />
            </marker>
            <filter id="soft-glow" x="-40%" y="-40%" width="180%" height="180%">
              <feGaussianBlur stdDeviation="5" result="blur" />
              <feMerge>
                <feMergeNode in="blur" />
                <feMergeNode in="SourceGraphic" />
              </feMerge>
            </filter>
            <linearGradient id="corridor-fill" x1="0" x2="1" y1="0" y2="1">
              <stop offset="0%" stopColor="#ff5b6b" stopOpacity="0.16" />
              <stop offset="55%" stopColor="#f6b84b" stopOpacity="0.07" />
              <stop offset="100%" stopColor="#54f2a4" stopOpacity="0.05" />
            </linearGradient>
          </defs>

          <rect x="22" y="24" width="916" height="508" rx="18" fill="rgba(255,255,255,0.018)" stroke="rgba(255,255,255,0.08)" />
          <path d="M 145 85 L 785 85 L 855 420 L 130 465 Z" fill="url(#corridor-fill)" stroke="rgba(32,211,238,0.13)" strokeDasharray="6 10" />
          <path d="M 180 128 C 285 188 345 235 410 270 C 535 310 665 360 790 386" fill="none" stroke="#ff5b6b" strokeWidth="18" opacity="0.08" />

          <g transform="translate(46 52)">
            <text fill="#9fb3bd" fontSize="12" fontWeight="700">MUNICH Tucherpark / South Corridor</text>
            <text y="20" fill="#edf6f7" fontSize="16" fontWeight="700">N-1 corridor loading screen</text>
            <text y="39" fill="#9fb3bd" fontSize="12">AI Factory baseload + EV evening peak + low solar output</text>
          </g>

          <g transform="translate(662 46)">
            <rect width="226" height="70" rx="12" fill="rgba(8,12,16,0.78)" stroke="rgba(255,255,255,0.1)" />
            <text x="16" y="24" fill="#9fb3bd" fontSize="10" fontWeight="700">LIVE RISK SNAPSHOT</text>
            <text x="16" y="50" fill="#edf6f7" fontSize="18" fontWeight="700">{loading(maxLoading)}</text>
            <text x="78" y="50" fill="#9fb3bd" fontSize="12">max loading</text>
            <text x="168" y="50" fill="#ff5b6b" fontSize="12" fontWeight="700">{criticalCount} critical</text>
          </g>

          {supportTies.map((tie) => (
            <g key={tie.label}>
              <path d={tie.d} fill="none" stroke="rgba(84,242,164,0.5)" strokeDasharray="7 8" strokeWidth="2.5" />
              <rect x={tie.x - 58} y={tie.y - 13} width="116" height="23" rx="8" fill="rgba(8,12,16,0.82)" stroke="rgba(84,242,164,0.22)" />
              <text x={tie.x} y={tie.y + 3} fill="#9fb3bd" fontSize="10" textAnchor="middle">{tie.label}</text>
            </g>
          ))}

          {circuits.map((circuit) => {
            const line = byId.get(circuit.id);
            const tone = toneFor(line?.status ?? "stable");
            const strokeWidth = line ? Math.max(3, Math.min(8, line.loading * 3.2)) : 3;
            const badgeWidth = circuit.labelWidth ?? 88;
            return (
              <g key={circuit.id}>
                <path d={circuit.d} fill="none" stroke={tone.stroke} strokeLinecap="round" strokeWidth={strokeWidth + 10} opacity="0.14" />
                <path
                  d={circuit.d}
                  fill="none"
                  markerEnd="url(#flow-arrow)"
                  stroke={tone.stroke}
                  strokeLinecap="round"
                  strokeWidth={strokeWidth}
                  style={{ filter: tone.glow }}
                />
                <g transform={`translate(${circuit.labelX} ${circuit.labelY})`}>
                  <rect x={-badgeWidth / 2} y="-18" width={badgeWidth} height="36" rx="8" fill="#080c10" stroke="rgba(255,255,255,0.14)" />
                  <text y="-2" textAnchor="middle" fill="#edf6f7" fontSize="12" fontWeight="700">{circuit.id}</text>
                  <text y="12" textAnchor="middle" fill={tone.fill} fontSize="11">{line ? loading(line.loading) : "n/a"}</text>
                </g>
              </g>
            );
          })}

          {buses.map((bus) => {
            const color = busTone(bus.id, lines);
            return (
              <g key={bus.id}>
                <g transform={`translate(${bus.x} ${bus.y})`} filter="url(#soft-glow)">
                  <circle r="24" fill="#080c10" stroke={color} strokeWidth="3.5" />
                  <line x1="-13" x2="13" y1="-8" y2="-8" stroke={color} strokeWidth="3.5" strokeLinecap="round" />
                  <line x1="-13" x2="13" y1="0" y2="0" stroke={color} strokeWidth="3.5" strokeLinecap="round" />
                  <line x1="-13" x2="13" y1="8" y2="8" stroke={color} strokeWidth="3.5" strokeLinecap="round" />
                </g>
                <g transform={`translate(${bus.labelX} ${bus.labelY})`}>
                  <rect width={bus.labelWidth} height="48" rx="9" fill="#080c10" stroke="rgba(255,255,255,0.14)" />
                  <text x={bus.labelWidth / 2} y="20" textAnchor="middle" fill="#edf6f7" fontSize="13" fontWeight="700">{bus.label}</text>
                  <text x={bus.labelWidth / 2} y="36" textAnchor="middle" fill="#9fb3bd" fontSize="10">{bus.role}</text>
                </g>
              </g>
            );
          })}

          <g transform="translate(46 492)">
            <rect width="534" height="28" rx="9" fill="rgba(8,12,16,0.72)" stroke="rgba(255,255,255,0.08)" />
            <text x="14" y="18" fill="#9fb3bd" fontSize="11">Validated staged plan:</text>
            <text x="136" y="18" fill="#54f2a4" fontSize="11" fontWeight="700">line_9 switching + smart EV shift + 10 MW AI deferral + storage support</text>
          </g>
        </svg>
      </div>
    </div>
  );
}
