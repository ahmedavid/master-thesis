import { Button } from "@/components/ui/button";

interface Props {
  yaml: string;
}

export function ScriptViewer({ yaml }: Props) {
  function handleCopy() {
    navigator.clipboard.writeText(yaml);
  }

  function handleDownload() {
    const blob = new Blob([yaml], { type: "text/yaml" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "test_script.yaml";
    a.click();
    URL.revokeObjectURL(url);
  }

  const lines = yaml.split("\n");

  return (
    <div className="space-y-3">
      <div className="flex gap-2">
        <Button variant="outline" size="sm" onClick={handleCopy}>
          Copy
        </Button>
        <Button variant="outline" size="sm" onClick={handleDownload}>
          Download .yaml
        </Button>
      </div>
      <div className="max-h-[600px] overflow-auto rounded-lg border bg-muted/30">
        <pre className="p-4 text-sm">
          <code>
            {lines.map((line, i) => (
              <div key={i} className="flex">
                <span className="mr-4 inline-block w-8 select-none text-right text-muted-foreground">
                  {i + 1}
                </span>
                <span>{line}</span>
              </div>
            ))}
          </code>
        </pre>
      </div>
    </div>
  );
}
