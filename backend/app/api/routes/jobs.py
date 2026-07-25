from fastapi import APIRouter, Query, status
from uuid import UUID

from app.api.dependencies.auth import CurrentUser, DbSession
from app.schemas.job import JobCreateRequest, JobResponse
from app.services.job_service import JobService

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("", response_model=list[JobResponse])
async def list_jobs(session: DbSession, limit: int = Query(default=20, ge=1, le=100), offset: int = Query(default=0, ge=0)) -> list[JobResponse]:
    return await JobService(session).list(limit, offset)


@router.get("/{job_id}", response_model=JobResponse)
async def get_job(job_id: UUID, session: DbSession) -> JobResponse:
    return await JobService(session).get(job_id)


@router.post("", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
async def create_job(payload: JobCreateRequest, _: CurrentUser, session: DbSession) -> JobResponse:
    return await JobService(session).create(payload)
