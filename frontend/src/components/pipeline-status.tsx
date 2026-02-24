import { Badge } from "@/components/ui/badge";
import type { ExtractionResult } from "@/types";

const statusConfig: Record<string, { label: string; color: string }> = {
  created: { label: "Documents Needed", color: "bg-gray-100 text-gray-800" },
  extracted: { label: "Extracted", color: "bg-blue-100 text-blue-800" },
  generated: { label: "Generated", color: "bg-green-100 text-green-800" },
  simulated: { label: "Simulated", color: "bg-purple-100 text-purple-800" },
};

interface Props {
  status: string;
  extractionResult?: ExtractionResult | null;
}

export function PipelineStatus({ status, extractionResult }: Props) {
  const config = statusConfig[status] ?? statusConfig.created;

  return (
    <div className="space-y-3">
      <div className="flex items-center gap-2">
        <span className="text-sm font-medium text-muted-foreground">Status:</span>
        <Badge variant="secondary" className={config.color}>
          {config.label}
        </Badge>
      </div>
      {extractionResult && (
        <div className="grid grid-cols-3 gap-3 text-sm">
          <Stat label="Pins" value={extractionResult.entities.pins} />
          <Stat label="Parameters" value={extractionResult.entities.parameters} />
          <Stat label="Tests" value={extractionResult.entities.test_procedures} />
          <Stat label="Instruments" value={extractionResult.entities.instruments} />
          <Stat label="Relationships" value={extractionResult.entities.relationships} />
          <Stat label="Device" value={extractionResult.entities.device} />
        </div>
      )}
    </div>
  );
}

function Stat({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="rounded-md border p-2">
      <p className="text-xs text-muted-foreground">{label}</p>
      <p className="font-semibold">{value}</p>
    </div>
  );
}
