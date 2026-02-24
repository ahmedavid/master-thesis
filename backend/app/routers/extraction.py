from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.sqlite import get_session
from app.models.database import Document, Project
from app.services.extraction_service import extract_entities
from app.services.kg_service import persist_extraction

router = APIRouter(prefix="/api/projects/{project_id}", tags=["extraction"])


@router.post("/extract")
async def trigger_extraction(
    project_id: int,
    session: AsyncSession = Depends(get_session),
):
    project = await session.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Fetch both documents
    docs_result = await session.execute(
        select(Document).where(Document.project_id == project_id)
    )
    docs = {d.doc_type: d.content for d in docs_result.scalars().all()}

    if "test_description" not in docs or "datasheet" not in docs:
        raise HTTPException(
            status_code=400,
            detail="Both test_description and datasheet must be uploaded before extraction",
        )

    # Run extraction
    result = await extract_entities(docs["test_description"], docs["datasheet"])

    # Persist to Neo4j
    await persist_extraction(project_id, result)

    # Update project status
    project.status = "extracted"
    await session.commit()

    return {
        "status": "success",
        "entities": {
            "device": result.device.name,
            "pins": len(result.pins),
            "parameters": len(result.electrical_parameters),
            "test_procedures": len(result.test_procedures),
            "instruments": len(result.instruments),
            "relationships": len(result.parameter_test_links) + len(result.test_instrument_links),
        },
    }
