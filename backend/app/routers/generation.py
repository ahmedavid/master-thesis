from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.sqlite import get_session
from app.models.database import GeneratedScript, Project
from app.services.generation_service import generate_script

router = APIRouter(prefix="/api/projects/{project_id}", tags=["generation"])


class ScriptResponse(BaseModel):
    id: int
    yaml_content: str

    model_config = {"from_attributes": True}


@router.post("/generate", response_model=ScriptResponse, status_code=201)
async def trigger_generation(
    project_id: int,
    session: AsyncSession = Depends(get_session),
):
    project = await session.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if project.status not in ("extracted", "generated"):
        raise HTTPException(
            status_code=400,
            detail="Entity extraction must be completed before generation",
        )

    yaml_content = await generate_script(project_id)

    script = GeneratedScript(project_id=project_id, yaml_content=yaml_content)
    session.add(script)

    project.status = "generated"
    await session.commit()
    await session.refresh(script)
    return script


@router.get("/scripts", response_model=list[ScriptResponse])
async def list_scripts(
    project_id: int,
    session: AsyncSession = Depends(get_session),
):
    result = await session.execute(
        select(GeneratedScript)
        .where(GeneratedScript.project_id == project_id)
        .order_by(GeneratedScript.id.desc())
    )
    return result.scalars().all()
