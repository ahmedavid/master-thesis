import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Separator } from "@/components/ui/separator";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { FileUpload } from "@/components/file-upload";
import { PipelineStatus } from "@/components/pipeline-status";
import { KnowledgeGraphSwitch as KnowledgeGraph } from "@/components/knowledge-graph-switch";
import { ScriptViewer } from "@/components/script-viewer";
import { SimulationResultsView } from "@/components/simulation-results";
import { SchemaGraph } from "@/components/schema-graph";
import {
  getProject,
  listDocuments,
  uploadDocument,
  triggerExtraction,
  triggerGeneration,
  triggerSimulation,
  getKnowledgeGraph,
  listScripts,
} from "@/lib/api";
import type {
  Project,
  Document,
  ExtractionResult,
  GraphData,
  Script,
  SimulationResult,
} from "@/types";

export function ProjectDetailPage() {
  const { id } = useParams<{ id: string }>();
  const projectId = Number(id);

  const [project, setProject] = useState<Project | null>(null);
  const [docs, setDocs] = useState<Document[]>([]);
  const [extractionResult, setExtractionResult] =
    useState<ExtractionResult | null>(null);
  const [graphData, setGraphData] = useState<GraphData | null>(null);
  const [scripts, setScripts] = useState<Script[]>([]);
  const [simulationResult, setSimulationResult] =
    useState<SimulationResult | null>(null);
  const [loading, setLoading] = useState("");
  const [error, setError] = useState("");

  // Load project data
  useEffect(() => {
    getProject(projectId).then(setProject);
    listDocuments(projectId).then(setDocs);
    listScripts(projectId).then(setScripts);
  }, [projectId]);

  // Load graph when project is extracted
  useEffect(() => {
    if (project && project.status !== "created") {
      getKnowledgeGraph(projectId).then(setGraphData);
    }
  }, [project, projectId]);

  const hasTestDesc = docs.some((d) => d.doc_type === "test_description");
  const hasDatasheet = docs.some((d) => d.doc_type === "datasheet");
  const canExtract = hasTestDesc && hasDatasheet && project?.status === "created";
  const canGenerate =
    project?.status === "extracted" || project?.status === "generated" || project?.status === "simulated";
  const canSimulate =
    project?.status === "generated" || project?.status === "simulated";

  async function handleUpload(
    file: File,
    docType: "test_description" | "datasheet"
  ) {
    setError("");
    setLoading(`Uploading ${docType}...`);
    try {
      const doc = await uploadDocument(projectId, file, docType);
      setDocs((prev) => {
        const filtered = prev.filter((d) => d.doc_type !== docType);
        return [...filtered, doc];
      });
    } catch (e) {
      setError(String(e));
    } finally {
      setLoading("");
    }
  }

  async function handleExtract() {
    setError("");
    setLoading("Extracting entities... This may take a minute.");
    try {
      const result = await triggerExtraction(projectId);
      setExtractionResult(result);
      setProject((prev) => (prev ? { ...prev, status: "extracted" } : prev));
      // Load graph after extraction
      const graph = await getKnowledgeGraph(projectId);
      setGraphData(graph);
    } catch (e) {
      setError(String(e));
    } finally {
      setLoading("");
    }
  }

  async function handleGenerate() {
    setError("");
    setLoading("Generating test script... This may take a minute.");
    try {
      const script = await triggerGeneration(projectId);
      setScripts((prev) => [script, ...prev]);
      setProject((prev) => (prev ? { ...prev, status: "generated" } : prev));
    } catch (e) {
      setError(String(e));
    } finally {
      setLoading("");
    }
  }

  async function handleSimulate() {
    setError("");
    setLoading("Running simulation...");
    try {
      const result = await triggerSimulation(projectId);
      setSimulationResult(result);
      setProject((prev) => (prev ? { ...prev, status: "simulated" } : prev));
    } catch (e) {
      setError(String(e));
    } finally {
      setLoading("");
    }
  }

  if (!project) {
    return <p className="text-muted-foreground">Loading...</p>;
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center gap-3">
        <Link
          to="/"
          className="text-sm text-muted-foreground hover:text-foreground"
        >
          Projects
        </Link>
        <span className="text-muted-foreground">/</span>
        <h1 className="text-2xl font-bold">{project.name}</h1>
      </div>

      <PipelineStatus
        status={project.status}
        extractionResult={extractionResult}
      />

      {error && (
        <div className="rounded-md border border-red-200 bg-red-50 p-3 text-sm text-red-800">
          {error}
        </div>
      )}

      {loading && (
        <div className="rounded-md border border-blue-200 bg-blue-50 p-3 text-sm text-blue-800">
          {loading}
        </div>
      )}

      <Separator />

      <Tabs defaultValue="upload">
        <TabsList>
          <TabsTrigger value="upload">Upload</TabsTrigger>
          <TabsTrigger value="schema">
            Schema Graph
          </TabsTrigger>
          <TabsTrigger value="graph" disabled={project.status === "created"}>
            Knowledge Graph
          </TabsTrigger>
          <TabsTrigger value="script" disabled={scripts.length === 0}>
            Test Script
          </TabsTrigger>
          <TabsTrigger value="simulation" disabled={!simulationResult}>
            Simulation
          </TabsTrigger>
        </TabsList>

        {/* Upload Tab */}
        <TabsContent value="upload" className="space-y-4">
          <div className="grid gap-4 sm:grid-cols-2">
            <div className="space-y-2">
              <h3 className="text-sm font-medium">Test Description</h3>
              <FileUpload
                label="Drop test_description.md here"
                uploadedFilename={
                  docs.find((d) => d.doc_type === "test_description")?.filename
                }
                onFileSelected={(f) => handleUpload(f, "test_description")}
                disabled={!!loading}
              />
            </div>
            <div className="space-y-2">
              <h3 className="text-sm font-medium">Datasheet</h3>
              <FileUpload
                label="Drop datasheet.md here"
                uploadedFilename={
                  docs.find((d) => d.doc_type === "datasheet")?.filename
                }
                onFileSelected={(f) => handleUpload(f, "datasheet")}
                disabled={!!loading}
              />
            </div>
          </div>

          <div className="flex gap-3">
            <Button
              onClick={handleExtract}
              disabled={!canExtract || !!loading}
            >
              Extract Entities
            </Button>
            <Button
              onClick={handleGenerate}
              disabled={!canGenerate || !!loading}
              variant={canGenerate ? "default" : "secondary"}
            >
              Generate Test Script
            </Button>
            <Button
              onClick={handleSimulate}
              disabled={!canSimulate || !!loading}
              variant={canSimulate ? "default" : "secondary"}
            >
              Simulate
            </Button>
          </div>
        </TabsContent>

        {/* Schema Graph Tab */}
        <TabsContent value="schema">
          <SchemaGraph />
        </TabsContent>

        {/* Knowledge Graph Tab */}
        <TabsContent value="graph">
          {graphData && graphData.nodes.length > 0 ? (
            <KnowledgeGraph data={graphData} />
          ) : (
            <p className="text-muted-foreground">
              No graph data available. Run extraction first.
            </p>
          )}
        </TabsContent>

        {/* Script Tab */}
        <TabsContent value="script">
          {scripts.length > 0 ? (
            <ScriptViewer yaml={scripts[0].yaml_content} />
          ) : (
            <p className="text-muted-foreground">
              No scripts generated yet. Run generation first.
            </p>
          )}
        </TabsContent>

        {/* Simulation Tab */}
        <TabsContent value="simulation">
          {simulationResult ? (
            <SimulationResultsView result={simulationResult} />
          ) : (
            <p className="text-muted-foreground">
              No simulation results yet. Run simulation first.
            </p>
          )}
        </TabsContent>
      </Tabs>
    </div>
  );
}
