from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundError
from app.repositories.job_repository import JobRepository
from app.schemas.job import JobCreateRequest, JobResponse


class JobService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.jobs = JobRepository(session)

    async def create(self, payload: JobCreateRequest) -> JobResponse:
        job = await self.jobs.create(payload.model_dump())
        await self.session.commit()
        return JobResponse.model_validate(job)

    async def list(self, limit: int, offset: int) -> list[JobResponse]:
        return [JobResponse.model_validate(job) for job in await self.jobs.list_active(limit, offset)]

    async def get(self, job_id: UUID) -> JobResponse:
        job = await self.jobs.get(job_id)
        if job is None:
            raise NotFoundError("Job not found")
        return JobResponse.model_validate(job)
