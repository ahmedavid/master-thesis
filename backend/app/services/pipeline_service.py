"""End-to-end pipeline orchestrator. Used by evaluation scripts and API."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.database import Document, GeneratedScript, Project
from app.services.extraction_service import extract_entities
from app.services.generation_service import generate_script
from app.services.kg_service import persist_extraction


async def run_pipeline(
    session: AsyncSession,
    project_name: str,
    test_description: str,
    datasheet: str,
) -> str:
    """Run the full extraction → KG → generation pipeline. Returns YAML string."""

    # Create project
    project = Project(name=project_name, status="created")
    session.add(project)
    await session.commit()
    await session.refresh(project)

    # Store documents
    for doc_type, content in [("test_description", test_description), ("datasheet", datasheet)]:
        doc = Document(
            project_id=project.id,
            doc_type=doc_type,
            filename=f"{doc_type}.md",
            content=content,
        )
        session.add(doc)
    await session.commit()

    # Extract entities
    extraction_result = await extract_entities(test_description, datasheet)
    await persist_extraction(project.id, extraction_result)
    project.status = "extracted"
    await session.commit()

    # Generate script
    yaml_content = await generate_script(project.id)
    script = GeneratedScript(project_id=project.id, yaml_content=yaml_content)
    session.add(script)
    project.status = "generated"
    await session.commit()

    return yaml_content
