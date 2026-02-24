export interface Project {
  id: number;
  name: string;
  status: "created" | "extracted" | "generated" | "simulated";
}

export interface Document {
  id: number;
  doc_type: "test_description" | "datasheet";
  filename: string;
}

export interface ExtractionResult {
  status: string;
  entities: {
    device: string;
    pins: number;
    parameters: number;
    test_procedures: number;
    instruments: number;
    relationships: number;
  };
}

export interface Script {
  id: number;
  yaml_content: string;
}

export interface GraphNode {
  id: number;
  labels: string[];
  props: Record<string, unknown>;
}

export interface GraphEdge {
  source: number;
  target: number;
  relationship: string;
}

export interface GraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
}

export interface StepLog {
  action: "SET" | "WAIT" | "MEASURE";
  instrument: string | null;
  command: string | null;
  parameters: Record<string, unknown> | null;
  result: number | null;
  save_as: string | null;
  duration_seconds: number | null;
}

export interface AssertionResult {
  variable: string;
  measured_value: number;
  condition: "between" | "greater_than" | "less_than" | "equals";
  expected_min: number | null;
  expected_max: number | null;
  expected_value: number | null;
  unit: string;
  passed: boolean;
  on_fail: "FAIL" | "WARN";
}

export interface TestResult {
  test_id: string;
  test_name: string;
  status: "PASS" | "FAIL";
  assertions: AssertionResult[];
  steps_executed: StepLog[];
}

export interface SimulationResult {
  project_id: number;
  script_name: string;
  timestamp: string;
  overall_status: "PASS" | "FAIL";
  tests_passed: number;
  tests_failed: number;
  tests_total: number;
  duration_simulated_seconds: number;
  test_results: TestResult[];
}
