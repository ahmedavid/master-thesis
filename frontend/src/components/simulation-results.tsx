import { useState } from "react";
import { Badge } from "@/components/ui/badge";
import { Separator } from "@/components/ui/separator";
import type { SimulationResult, TestResult, AssertionResult } from "@/types";

interface Props {
  result: SimulationResult;
}

export function SimulationResultsView({ result }: Props) {
  return (
    <div className="space-y-6">
      {/* Overall Summary */}
      <div className="flex items-center gap-4">
        <StatusBadge status={result.overall_status} size="lg" />
        <div className="text-sm text-muted-foreground">
          <span className="font-medium text-foreground">
            {result.tests_passed}/{result.tests_total}
          </span>{" "}
          tests passed &middot; Simulated{" "}
          {result.duration_simulated_seconds.toFixed(1)}s
        </div>
      </div>

      <Separator />

      {/* Per-test results */}
      <div className="space-y-3">
        {result.test_results.map((tr) => (
          <TestResultCard key={tr.test_id} result={tr} />
        ))}
      </div>
    </div>
  );
}

function TestResultCard({ result }: { result: TestResult }) {
  const [expanded, setExpanded] = useState(false);

  return (
    <div className="rounded-md border">
      <button
        className="flex w-full items-center gap-3 p-3 text-left hover:bg-muted/50"
        onClick={() => setExpanded(!expanded)}
      >
        <StatusBadge status={result.status} />
        <span className="text-sm font-medium">
          {result.test_id}: {result.test_name}
        </span>
        <span className="ml-auto text-xs text-muted-foreground">
          {result.assertions.filter((a) => a.passed).length}/
          {result.assertions.length} assertions
          {expanded ? " ▴" : " ▾"}
        </span>
      </button>

      {expanded && (
        <div className="border-t px-3 pb-3 pt-2 space-y-4">
          {/* Assertions */}
          <div>
            <h4 className="text-xs font-semibold text-muted-foreground mb-2">
              Assertions
            </h4>
            <div className="space-y-1">
              {result.assertions.map((a, i) => (
                <AssertionRow key={i} assertion={a} />
              ))}
            </div>
          </div>

          {/* Steps */}
          <div>
            <h4 className="text-xs font-semibold text-muted-foreground mb-2">
              Steps Executed
            </h4>
            <div className="overflow-x-auto">
              <table className="w-full text-xs">
                <thead>
                  <tr className="border-b text-left text-muted-foreground">
                    <th className="pb-1 pr-3">Action</th>
                    <th className="pb-1 pr-3">Instrument</th>
                    <th className="pb-1 pr-3">Command</th>
                    <th className="pb-1 pr-3">Details</th>
                  </tr>
                </thead>
                <tbody>
                  {result.steps_executed.map((step, i) => (
                    <tr key={i} className="border-b last:border-0">
                      <td className="py-1 pr-3">
                        <span
                          className={
                            step.action === "MEASURE"
                              ? "font-semibold text-blue-600"
                              : step.action === "WAIT"
                                ? "text-amber-600"
                                : "text-muted-foreground"
                          }
                        >
                          {step.action}
                        </span>
                      </td>
                      <td className="py-1 pr-3 font-mono">
                        {step.instrument ?? "—"}
                      </td>
                      <td className="py-1 pr-3 font-mono">
                        {step.command ?? "—"}
                      </td>
                      <td className="py-1 pr-3">
                        {step.action === "MEASURE" && step.result != null ? (
                          <span className="font-mono">
                            {step.save_as} = {step.result.toFixed(6)}
                          </span>
                        ) : step.action === "WAIT" ? (
                          <span>{step.duration_seconds}s</span>
                        ) : step.parameters &&
                          Object.keys(step.parameters).length > 0 ? (
                          <span className="font-mono text-muted-foreground">
                            {formatParams(step.parameters)}
                          </span>
                        ) : (
                          "—"
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function AssertionRow({ assertion }: { assertion: AssertionResult }) {
  const expected = formatExpected(assertion);

  return (
    <div
      className={`flex items-center gap-2 rounded px-2 py-1 text-xs ${
        assertion.passed
          ? "bg-green-50 text-green-800"
          : assertion.on_fail === "WARN"
            ? "bg-yellow-50 text-yellow-800"
            : "bg-red-50 text-red-800"
      }`}
    >
      <span className="font-semibold">
        {assertion.passed ? "PASS" : assertion.on_fail}
      </span>
      <span className="font-mono">{assertion.variable}</span>
      <span>=</span>
      <span className="font-mono font-semibold">
        {assertion.measured_value.toFixed(4)}
      </span>
      <span className="text-muted-foreground">{assertion.unit}</span>
      <span className="ml-auto text-muted-foreground">{expected}</span>
    </div>
  );
}

function StatusBadge({
  status,
  size = "sm",
}: {
  status: "PASS" | "FAIL";
  size?: "sm" | "lg";
}) {
  const colors =
    status === "PASS"
      ? "bg-green-100 text-green-800"
      : "bg-red-100 text-red-800";

  return (
    <Badge
      variant="secondary"
      className={`${colors} ${size === "lg" ? "text-base px-3 py-1" : ""}`}
    >
      {status}
    </Badge>
  );
}

function formatExpected(a: AssertionResult): string {
  if (a.condition === "between") {
    return `${a.expected_min} ≤ x ≤ ${a.expected_max}`;
  }
  if (a.condition === "greater_than") {
    return `x > ${a.expected_min}`;
  }
  if (a.condition === "less_than") {
    return `x < ${a.expected_max}`;
  }
  if (a.condition === "equals") {
    return `x = ${a.expected_value}`;
  }
  return "";
}

function formatParams(params: Record<string, unknown>): string {
  return Object.entries(params)
    .map(([k, v]) => `${k}=${v}`)
    .join(", ");
}
