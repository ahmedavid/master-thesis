import { KnowledgeGraph } from "@/components/knowledge-graph";
import { KnowledgeGraphForce } from "@/components/knowledge-graph-force";
import type { GraphData } from "@/types";

interface Props {
  data: GraphData;
}

const renderer = import.meta.env.VITE_GRAPH_RENDERER ?? "xyflow";

export function KnowledgeGraphSwitch({ data }: Props) {
  if (renderer === "force2d") {
    return <KnowledgeGraphForce data={data} />;
  }
  return <KnowledgeGraph data={data} />;
}
