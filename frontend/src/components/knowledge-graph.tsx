import { useMemo } from "react";
import {
  ReactFlow,
  Background,
  Controls,
  type Node,
  type Edge,
} from "@xyflow/react";
import "@xyflow/react/dist/style.css";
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

interface Props {
  data: GraphData;
}

export function KnowledgeGraph({ data }: Props) {
  const { nodes, edges } = useMemo(() => {
    const angle = (2 * Math.PI) / Math.max(data.nodes.length, 1);

    const nodes: Node[] = data.nodes.map((n, i) => {
      const color = getNodeColor(n.labels);
      // Layout nodes in a circle
      const radius = 250 + data.nodes.length * 8;
      return {
        id: String(n.id),
        position: {
          x: 400 + radius * Math.cos(i * angle),
          y: 300 + radius * Math.sin(i * angle),
        },
        data: { label: getNodeLabel(n.props) },
        style: {
          background: color,
          color: "#fff",
          border: "none",
          borderRadius: "8px",
          padding: "8px 12px",
          fontSize: "12px",
          fontWeight: 600,
        },
      };
    });

    const edges: Edge[] = data.edges.map((e, i) => ({
      id: `e-${i}`,
      source: String(e.source),
      target: String(e.target),
      label: e.relationship,
      style: { stroke: "#94a3b8" },
      labelStyle: { fontSize: 10, fill: "#64748b" },
    }));

    return { nodes, edges };
  }, [data]);

  return (
    <div className="h-[500px] w-full rounded-lg border">
      <ReactFlow nodes={nodes} edges={edges} fitView>
        <Background />
        <Controls />
      </ReactFlow>
    </div>
  );
}
