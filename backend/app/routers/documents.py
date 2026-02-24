from fastapi import APIRouter, Depends, HTTPException, UploadFile
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.sqlite import get_session
from app.models.database import Document, Project

router = APIRouter(prefix="/api/projects/{project_id}/documents", tags=["documents"])


class DocumentResponse(BaseModel):
    id: int
    doc_type: str
    filename: str

    model_config = {"from_attributes": True}


@router.post("", response_model=DocumentResponse, status_code=201)
async def upload_document(
    project_id: int,
    file: UploadFile,
    doc_type: str,
    session: AsyncSession = Depends(get_session),
):
    project = await session.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if doc_type not in ("test_description", "datasheet"):
        raise HTTPException(status_code=400, detail="doc_type must be 'test_description' or 'datasheet'")

    content = (await file.read()).decode("utf-8")

    # Replace existing document of same type for this project
    existing = await session.execute(
        select(Document).where(Document.project_id == project_id, Document.doc_type == doc_type)
    )
    old = existing.scalar_one_or_none()
    if old:
        await session.delete(old)

    doc = Document(
        project_id=project_id,
        doc_type=doc_type,
        filename=file.filename or f"{doc_type}.md",
        content=content,
    )
    session.add(doc)
    await session.commit()
    await session.refresh(doc)
    return doc


@router.get("", response_model=list[DocumentResponse])
async def list_documents(
    project_id: int,
    session: AsyncSession = Depends(get_session),
):
    result = await session.execute(
        select(Document).where(Document.project_id == project_id)
    )
    return result.scalars().all()
