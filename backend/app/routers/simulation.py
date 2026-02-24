from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.sqlite import get_session
from app.models.database import GeneratedScript, Project, SimulationRun
from app.models.simulation import SimulationResult
from app.services.simulator_service import run_simulation

router = APIRouter(prefix="/api/projects/{project_id}", tags=["simulation"])


class SimulationSummaryResponse(BaseModel):
    id: int
    script_id: int
    overall_status: str
    tests_passed: int
    tests_failed: int
    tests_total: int
    duration_simulated_seconds: float

    model_config = {"from_attributes": True}


@router.post("/simulate", response_model=SimulationResult, status_code=201)
async def trigger_simulation(
    project_id: int,
    session: AsyncSession = Depends(get_session),
):
    project = await session.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if project.status not in ("generated", "simulated"):
        raise HTTPException(
            status_code=400,
            detail="Script must be generated before simulation",
        )

    # Get most recent script
    result = await session.execute(
        select(GeneratedScript)
        .where(GeneratedScript.project_id == project_id)
        .order_by(GeneratedScript.id.desc())
        .limit(1)
    )
    script = result.scalar_one_or_none()
    if not script:
        raise HTTPException(status_code=404, detail="No generated script found")

    # Run simulation
    sim_result = await run_simulation(project_id, script.yaml_content)

    # Persist result
    sim_run = SimulationRun(
        project_id=project_id,
        script_id=script.id,
        overall_status=sim_result.overall_status,
        tests_passed=sim_result.tests_passed,
        tests_failed=sim_result.tests_failed,
        tests_total=sim_result.tests_total,
        duration_simulated_seconds=sim_result.duration_simulated_seconds,
        result_json=sim_result.model_dump_json(),
    )
    session.add(sim_run)
    project.status = "simulated"
    await session.commit()

    return sim_result


@router.get("/simulations", response_model=list[SimulationSummaryResponse])
async def list_simulations(
    project_id: int,
    session: AsyncSession = Depends(get_session),
):
    result = await session.execute(
        select(SimulationRun)
        .where(SimulationRun.project_id == project_id)
        .order_by(SimulationRun.id.desc())
    )
    return result.scalars().all()


@router.get("/simulations/{simulation_id}", response_model=SimulationResult)
async def get_simulation(
    project_id: int,
    simulation_id: int,
    session: AsyncSession = Depends(get_session),
):
    sim = await session.get(SimulationRun, simulation_id)
    if not sim or sim.project_id != project_id:
        raise HTTPException(status_code=404, detail="Simulation not found")

    return SimulationResult.model_validate_json(sim.result_json)
