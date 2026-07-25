from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Job


class JobRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, values: dict[str, object]) -> Job:
        job = Job(**values)
        self.session.add(job)
        await self.session.flush()
        return job

    async def list_active(self, limit: int = 50, offset: int = 0) -> list[Job]:
        statement = select(Job).where(Job.is_active.is_(True)).order_by(Job.created_at.desc()).limit(limit).offset(offset)
        return list((await self.session.scalars(statement)).all())

    async def get(self, job_id: UUID) -> Job | None:
        return await self.session.scalar(select(Job).where(Job.id == job_id, Job.is_active.is_(True)))
