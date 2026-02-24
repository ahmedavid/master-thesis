import { useMemo, useCallback, useRef, useEffect, useState } from "react";
import ForceGraph2D from "react-force-graph-2d";
import type { GraphData } from "@/types";

const NODE_COLORS: Record<string, string> = {
  Device: "#3b82f6",
  Pin: "#22c55e",
  ElectricalParameter: "#f97316",
  AbsoluteMaxRating: "#eab308",
  ProtectionFeature: "#8b5cf6",
  TestProcedure: "#a855f7",
  Instrument: "#ef4444",
  TestCondition: "#06b6d4",
};

function getNodeLabel(props: Record<string, unknown>): string {
  return (
    (props.name as string) ||
    (props.symbol as string) ||
    (props.test_id as string) ||
    (props.abbreviation as string) ||
    (props.parameter as string) ||
    "?"
  );
}

function getNodeColor(labels: string[]): string {
  for (const label of labels) {
    if (NODE_COLORS[label]) return NODE_COLORS[label];
  }
  return "#6b7280";
}

interface ForceNode {
  id: string;
  label: string;
  color: string;
  entityType: string;
}

interface ForceLink {
  source: string;
  target: string;
  label: string;
}

interface ForceGraphData {
  nodes: ForceNode[];
  links: ForceLink[];
}

interface Props {
  data: GraphData;
}

export function KnowledgeGraphForce({ data }: Props) {
  const containerRef = useRef<HTMLDivElement>(null);
  const graphRef = useRef<{ zoomToFit: (ms?: number) => void }>(null);
  const [fullscreen, setFullscreen] = useState(false);
  const [showLegend, setShowLegend] = useState(false);
  const [dimensions, setDimensions] = useState({ width: 800, height: 500 });

  const graphData: ForceGraphData = useMemo(() => {
    const nodes: ForceNode[] = data.nodes.map((n) => ({
      id: String(n.id),
      label: getNodeLabel(n.props),
      color: getNodeColor(n.labels),
      entityType: n.labels[0] ?? "Unknown",
    }));

    const links: ForceLink[] = data.edges.map((e) => ({
      source: String(e.source),
      target: String(e.target),
      label: e.relationship,
    }));

    return { nodes, links };
  }, [data]);

  // Collect entity types actually present in the graph
  const legendEntries = useMemo(() => {
    const types = new Set<string>();
    for (const n of data.nodes) {
      for (const label of n.labels) {
        if (NODE_COLORS[label]) types.add(label);
      }
    }
    return Array.from(types).map((t) => ({ type: t, color: NODE_COLORS[t] }));
  }, [data]);

  // Update dimensions on resize and fullscreen toggle
  useEffect(() => {
    function updateSize() {
      if (fullscreen) {
        setDimensions({ width: window.innerWidth, height: window.innerHeight });
      } else if (containerRef.current) {
        setDimensions({ width: containerRef.current.clientWidth, height: 500 });
      }
    }
    updateSize();
    window.addEventListener("resize", updateSize);
    return () => window.removeEventListener("resize", updateSize);
  }, [fullscreen]);

  // Zoom to fit after graph stabilizes or fullscreen changes
  useEffect(() => {
    const timer = setTimeout(() => {
      graphRef.current?.zoomToFit(400);
    }, 500);
    return () => clearTimeout(timer);
  }, [graphData, fullscreen]);

  // Escape key exits fullscreen
  useEffect(() => {
    if (!fullscreen) return;
    function onKeyDown(e: KeyboardEvent) {
      if (e.key === "Escape") setFullscreen(false);
    }
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [fullscreen]);

  const paintNode = useCallback(
    (node: ForceNode, ctx: CanvasRenderingContext2D, globalScale: number) => {
      const fontSize = 12 / globalScale;
      const radius = 6;
      const x = (node as ForceNode & { x: number }).x;
      const y = (node as ForceNode & { y: number }).y;

      ctx.beginPath();
      ctx.arc(x, y, radius, 0, 2 * Math.PI);
      ctx.fillStyle = node.color;
      ctx.fill();

      ctx.font = `${fontSize}px Sans-Serif`;
      ctx.textAlign = "center";
      ctx.textBaseline = "top";
      ctx.fillStyle = fullscreen ? "#e2e8f0" : "#1e293b";
      ctx.fillText(node.label, x, y + radius + 2);
    },
    [fullscreen]
  );

  const paintLink = useCallback(
    (
      link: ForceLink,
      ctx: CanvasRenderingContext2D,
      globalScale: number
    ) => {
      const source = link.source as unknown as ForceNode & { x: number; y: number };
      const target = link.target as unknown as ForceNode & { x: number; y: number };
      if (!source.x || !target.x) return;

      const fontSize = 8 / globalScale;
      const midX = (source.x + target.x) / 2;
      const midY = (source.y + target.y) / 2;

      ctx.font = `${fontSize}px Sans-Serif`;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillStyle = fullscreen ? "#94a3b8" : "#64748b";
      ctx.fillText(link.label, midX, midY);
    },
    [fullscreen]
  );

  if (fullscreen) {
    return (
      <div className="fixed inset-0 z-50 bg-slate-900">
        <div className="absolute top-4 right-4 z-50 flex gap-2">
          <button
            onClick={() => setShowLegend((v) => !v)}
            className="rounded-md bg-slate-700 px-3 py-1.5 text-sm text-white hover:bg-slate-600"
          >
            Legend
          </button>
          <button
            onClick={() => setFullscreen(false)}
            className="rounded-md bg-slate-700 px-3 py-1.5 text-sm text-white hover:bg-slate-600"
          >
            Exit (Esc)
          </button>
        </div>
        {showLegend && (
          <Legend entries={legendEntries} dark />
        )}
        <ForceGraph2D
          ref={graphRef as React.MutableRefObject<never>}
          graphData={graphData}
          nodeCanvasObject={paintNode as never}
          linkCanvasObjectMode={() => "after"}
          linkCanvasObject={paintLink as never}
          linkColor={() => "#475569"}
          linkWidth={1.5}
          width={dimensions.width}
          height={dimensions.height}
          cooldownTicks={100}
          backgroundColor="#0f172a"
        />
      </div>
    );
  }

  return (
    <div ref={containerRef} className="relative h-[500px] w-full rounded-lg border">
      <div className="absolute top-2 right-2 z-10 flex gap-1.5">
        <button
          onClick={() => setShowLegend((v) => !v)}
          className="rounded-md border bg-white px-2 py-1 text-xs text-slate-600 hover:bg-slate-50"
        >
          Legend
        </button>
        <button
          onClick={() => setFullscreen(true)}
          className="rounded-md border bg-white px-2 py-1 text-xs text-slate-600 hover:bg-slate-50"
        >
          Fullscreen
        </button>
      </div>
      {showLegend && (
        <Legend entries={legendEntries} />
      )}
      <ForceGraph2D
        ref={graphRef as React.MutableRefObject<never>}
        graphData={graphData}
        nodeCanvasObject={paintNode as never}
        linkCanvasObjectMode={() => "after"}
        linkCanvasObject={paintLink as never}
        linkColor={() => "#94a3b8"}
        linkWidth={1.5}
        width={dimensions.width}
        height={500}
        cooldownTicks={100}
      />
    </div>
  );
}

function Legend({
  entries,
  dark = false,
}: {
  entries: { type: string; color: string }[];
  dark?: boolean;
}) {
  return (
    <div
      className={`absolute bottom-4 left-4 z-50 rounded-md p-3 text-xs ${
        dark
          ? "border border-slate-600 bg-slate-800 text-slate-200"
          : "border bg-white text-slate-700"
      }`}
    >
      <p className={`mb-1.5 font-semibold ${dark ? "text-slate-300" : "text-slate-500"}`}>
        Entity Types
      </p>
      <div className="flex flex-col gap-1">
        {entries.map((e) => (
          <div key={e.type} className="flex items-center gap-2">
            <span
              className="inline-block h-3 w-3 rounded-full"
              style={{ backgroundColor: e.color }}
            />
            <span>{e.type}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
