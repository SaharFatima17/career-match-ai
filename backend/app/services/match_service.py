from uuid import UUID

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundError
from app.models import Job, Match
from app.repositories.job_repository import JobRepository
from app.repositories.user_repository import UserRepository
from app.rag.workflow import MatchExplanationGenerator
from app.schemas.job import JobResponse
from app.schemas.match import MatchResponse


class MatchService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.users = UserRepository(session)
        self.jobs = JobRepository(session)
        self.explainer = MatchExplanationGenerator()

    async def refresh(self, user_id: UUID) -> list[MatchResponse]:
        profile = await self.users.get_profile(user_id)
        if profile is None:
            raise NotFoundError("Create your profile before generating matches")
        await self.session.execute(delete(Match).where(Match.user_id == user_id))
        profile_skills = {skill.strip().lower(): skill.strip() for skill in profile.skills if skill.strip()}
        ranked: list[tuple[object, float, list[str], list[str]]] = []
        for job in await self.jobs.list_active(limit=100):
            required = {skill.strip().lower(): skill.strip() for skill in job.required_skills if skill.strip()}
            overlap = [required[key] for key in required.keys() & profile_skills.keys()]
            missing = [required[key] for key in required.keys() - profile_skills.keys()]
            score = round((len(overlap) / max(len(required), 1)) * 85 + min(profile.years_experience * 2, 15), 1)
            ranked.append((job, min(score, 100), sorted(overlap), sorted(missing)))
        ranked.sort(key=lambda item: item[1], reverse=True)
        for rank, (job, score, overlap, missing) in enumerate(ranked, start=1):
            self.session.add(Match(user_id=user_id, job_id=job.id, score=score, ranking=rank, skill_overlap=overlap, missing_skills=missing, explanation=await self.explainer.generate(title=job.title, company=job.company, overlap=overlap, missing=missing, score=score)))
        await self.session.commit()
        return await self.list(user_id)

    async def list(self, user_id: UUID) -> list[MatchResponse]:
        rows = (
            await self.session.execute(
                select(Match, Job)
                .join(Job, Match.job_id == Job.id)
                .where(Match.user_id == user_id)
                .order_by(Match.ranking)
            )
        ).all()
        return [MatchResponse(id=match.id, score=match.score, ranking=match.ranking, skill_overlap=match.skill_overlap, missing_skills=match.missing_skills, explanation=match.explanation, job=JobResponse.model_validate(job)) for match, job in rows]
