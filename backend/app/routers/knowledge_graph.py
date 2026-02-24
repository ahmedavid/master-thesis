from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.sqlite import get_session
from app.models.database import Project
from app.services.kg_service import get_graph_for_visualization

router = APIRouter(prefix="/api/projects/{project_id}/knowledge-graph", tags=["knowledge_graph"])


@router.get("")
async def get_knowledge_graph(
    project_id: int,
    session: AsyncSession = Depends(get_session),
):
    project = await session.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    graph = await get_graph_for_visualization(project_id)
    return graph
