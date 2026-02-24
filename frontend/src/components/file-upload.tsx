import { useCallback, useState } from "react";
import { Card } from "@/components/ui/card";

interface Props {
  label: string;
  accept?: string;
  uploadedFilename?: string;
  onFileSelected: (file: File) => void;
  disabled?: boolean;
}

export function FileUpload({
  label,
  accept = ".md",
  uploadedFilename,
  onFileSelected,
  disabled,
}: Props) {
  const [dragOver, setDragOver] = useState(false);

  const handleDrop = useCallback(
    (e: React.DragEvent) => {
      e.preventDefault();
      setDragOver(false);
      const file = e.dataTransfer.files[0];
      if (file) onFileSelected(file);
    },
    [onFileSelected]
  );

  const handleChange = useCallback(
    (e: React.ChangeEvent<HTMLInputElement>) => {
      const file = e.target.files?.[0];
      if (file) onFileSelected(file);
    },
    [onFileSelected]
  );

  return (
    <Card
      className={`relative flex flex-col items-center justify-center gap-2 border-2 border-dashed p-6 transition-colors ${
        dragOver ? "border-primary bg-primary/5" : "border-muted-foreground/25"
      } ${disabled ? "pointer-events-none opacity-50" : "cursor-pointer"}`}
      onDragOver={(e) => {
        e.preventDefault();
        setDragOver(true);
      }}
      onDragLeave={() => setDragOver(false)}
      onDrop={handleDrop}
      onClick={() => {
        if (!disabled) {
          const input = document.createElement("input");
          input.type = "file";
          input.accept = accept;
          input.onchange = (e) =>
            handleChange(e as unknown as React.ChangeEvent<HTMLInputElement>);
          input.click();
        }
      }}
    >
      {uploadedFilename ? (
        <>
          <svg
            xmlns="http://www.w3.org/2000/svg"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
            className="h-8 w-8 text-green-600"
          >
            <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14" />
            <polyline points="22 4 12 14.01 9 11.01" />
          </svg>
          <p className="text-sm font-medium">{uploadedFilename}</p>
        </>
      ) : (
        <>
          <svg
            xmlns="http://www.w3.org/2000/svg"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
            className="h-8 w-8 text-muted-foreground"
          >
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
            <polyline points="17 8 12 3 7 8" />
            <line x1="12" x2="12" y1="3" y2="15" />
          </svg>
          <p className="text-sm text-muted-foreground">{label}</p>
        </>
      )}
    </Card>
  );
}
