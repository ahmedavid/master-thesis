import { useCallback, useRef, useEffect, useState } from "react";
import ForceGraph2D from "react-force-graph-2d";

const NODE_COLORS: Record<string, string> = {
  Device: "#3b82f6",
  Pin: "#22c55e",
  ElectricalParameter: "#f97316",
  AbsoluteMaxRating: "#eab308",
  ProtectionFeature: "#8b5cf6",
  TestProcedure: "#a855f7",
  Instrument: "#ef4444",
  TestCondition: "#06b6d4",
  TestStep: "#ec4899",
};

interface SchemaNode {
  id: string;
  label: string;
  color: string;
}

interface SchemaLink {
  source: string;
  target: string;
  label: string;
}

const SCHEMA_NODES: SchemaNode[] = [
  { id: "Device", label: "Device", color: NODE_COLORS.Device },
  { id: "Pin", label: "Pin", color: NODE_COLORS.Pin },
  { id: "ElectricalParameter", label: "ElectricalParameter", color: NODE_COLORS.ElectricalParameter },
  { id: "AbsoluteMaxRating", label: "AbsoluteMaxRating", color: NODE_COLORS.AbsoluteMaxRating },
  { id: "ProtectionFeature", label: "ProtectionFeature", color: NODE_COLORS.ProtectionFeature },
  { id: "TestCondition", label: "TestCondition", color: NODE_COLORS.TestCondition },
  { id: "TestProcedure", label: "TestProcedure", color: NODE_COLORS.TestProcedure },
  { id: "TestStep", label: "TestStep", color: NODE_COLORS.TestStep },
  { id: "Instrument", label: "Instrument", color: NODE_COLORS.Instrument },
];

const SCHEMA_LINKS: SchemaLink[] = [
  { source: "Device", target: "Pin", label: "HAS_PIN" },
  { source: "Device", target: "ElectricalParameter", label: "HAS_PARAMETER" },
  { source: "Device", target: "AbsoluteMaxRating", label: "HAS_MAX_RATING" },
  { source: "Device", target: "ProtectionFeature", label: "HAS_PROTECTION" },
  { source: "Device", target: "TestCondition", label: "HAS_TEST_CONDITION" },
  { source: "Device", target: "TestProcedure", label: "HAS_TEST_PROCEDURE" },
  { source: "Device", target: "Instrument", label: "USES_INSTRUMENT" },
  { source: "TestProcedure", target: "TestStep", label: "HAS_STEP" },
  { source: "TestProcedure", target: "ElectricalParameter", label: "TESTS_PARAMETER" },
  { source: "TestProcedure", target: "Instrument", label: "USES_INSTRUMENT" },
];

const SCHEMA_DATA = { nodes: SCHEMA_NODES, links: SCHEMA_LINKS };

export function SchemaGraph() {
  const containerRef = useRef<HTMLDivElement>(null);
  const graphRef = useRef<{ zoomToFit: (ms?: number) => void }>(null);
  const [fullscreen, setFullscreen] = useState(false);
  const [dimensions, setDimensions] = useState({ width: 800, height: 500 });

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

  useEffect(() => {
    const timer = setTimeout(() => {
      graphRef.current?.zoomToFit(400);
    }, 500);
    return () => clearTimeout(timer);
  }, [fullscreen]);

  useEffect(() => {
    if (!fullscreen) return;
    function onKeyDown(e: KeyboardEvent) {
      if (e.key === "Escape") setFullscreen(false);
    }
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [fullscreen]);

  const paintNode = useCallback(
    (node: SchemaNode, ctx: CanvasRenderingContext2D, globalScale: number) => {
      const x = (node as SchemaNode & { x: number }).x;
      const y = (node as SchemaNode & { y: number }).y;
      const fontSize = 14 / globalScale;
      const radius = 10;

      // Draw circle
      ctx.beginPath();
      ctx.arc(x, y, radius, 0, 2 * Math.PI);
      ctx.fillStyle = node.color;
      ctx.fill();
      ctx.strokeStyle = fullscreen ? "#475569" : "#cbd5e1";
      ctx.lineWidth = 1.5 / globalScale;
      ctx.stroke();

      // Draw label
      ctx.font = `bold ${fontSize}px Sans-Serif`;
      ctx.textAlign = "center";
      ctx.textBaseline = "top";
      ctx.fillStyle = fullscreen ? "#e2e8f0" : "#1e293b";
      ctx.fillText(node.label, x, y + radius + 4);
    },
    [fullscreen]
  );

  const paintLink = useCallback(
    (
      link: SchemaLink,
      ctx: CanvasRenderingContext2D,
      globalScale: number
    ) => {
      const source = link.source as unknown as SchemaNode & { x: number; y: number };
      const target = link.target as unknown as SchemaNode & { x: number; y: number };
      if (!source.x || !target.x) return;

      const fontSize = 10 / globalScale;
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

  const graphProps = {
    ref: graphRef as React.MutableRefObject<never>,
    graphData: SCHEMA_DATA,
    nodeCanvasObject: paintNode as never,
    linkCanvasObjectMode: (() => "after") as never,
    linkCanvasObject: paintLink as never,
    linkWidth: 2,
    linkDirectionalArrowLength: 6,
    linkDirectionalArrowRelPos: 0.75,
    cooldownTicks: 100,
    d3VelocityDecay: 0.3,
  };

  if (fullscreen) {
    return (
      <div className="fixed inset-0 z-50 bg-slate-900">
        <button
          onClick={() => setFullscreen(false)}
          className="absolute top-4 right-4 z-50 rounded-md bg-slate-700 px-3 py-1.5 text-sm text-white hover:bg-slate-600"
        >
          Exit (Esc)
        </button>
        <ForceGraph2D
          {...graphProps}
          linkColor={() => "#475569"}
          linkDirectionalArrowColor={() => "#475569"}
          width={dimensions.width}
          height={dimensions.height}
          backgroundColor="#0f172a"
        />
      </div>
    );
  }

  return (
    <div ref={containerRef} className="relative h-[500px] w-full rounded-lg border">
      <button
        onClick={() => setFullscreen(true)}
        className="absolute top-2 right-2 z-10 rounded-md border bg-white px-2 py-1 text-xs text-slate-600 hover:bg-slate-50"
      >
        Fullscreen
      </button>
      <ForceGraph2D
        {...graphProps}
        linkColor={() => "#94a3b8"}
        linkDirectionalArrowColor={() => "#94a3b8"}
        width={dimensions.width}
        height={500}
      />
    </div>
  );
}
