import type {
  Project,
  Document,
  ExtractionResult,
  Script,
  GraphData,
  SimulationResult,
} from "@/types";

const BASE = "/api";

async function request<T>(url: string, options?: RequestInit): Promise<T> {
  const res = await fetch(url, options);
  if (!res.ok) {
    const body = await res.text();
    throw new Error(`${res.status}: ${body}`);
  }
  return res.json();
}

// Projects
export function listProjects() {
  return request<Project[]>(`${BASE}/projects`);
}

export function getProject(id: number) {
  return request<Project>(`${BASE}/projects/${id}`);
}

export function createProject(name: string) {
  return request<Project>(`${BASE}/projects`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name }),
  });
}

export async function deleteProject(id: number) {
  const res = await fetch(`${BASE}/projects/${id}`, { method: "DELETE" });
  if (!res.ok) {
    const body = await res.text();
    throw new Error(`${res.status}: ${body}`);
  }
}

// Documents
export function listDocuments(projectId: number) {
  return request<Document[]>(`${BASE}/projects/${projectId}/documents`);
}

export function uploadDocument(
  projectId: number,
  file: File,
  docType: "test_description" | "datasheet"
) {
  const form = new FormData();
  form.append("file", file);
  return request<Document>(
    `${BASE}/projects/${projectId}/documents?doc_type=${docType}`,
    { method: "POST", body: form }
  );
}

// Extraction
export function triggerExtraction(projectId: number) {
  return request<ExtractionResult>(
    `${BASE}/projects/${projectId}/extract`,
    { method: "POST" }
  );
}

// Generation
export function triggerGeneration(projectId: number) {
  return request<Script>(`${BASE}/projects/${projectId}/generate`, {
    method: "POST",
  });
}

export function listScripts(projectId: number) {
  return request<Script[]>(`${BASE}/projects/${projectId}/scripts`);
}

// Knowledge Graph
export function getKnowledgeGraph(projectId: number) {
  return request<GraphData>(
    `${BASE}/projects/${projectId}/knowledge-graph`
  );
}

// Simulation
export function triggerSimulation(projectId: number) {
  return request<SimulationResult>(
    `${BASE}/projects/${projectId}/simulate`,
    { method: "POST" }
  );
}
