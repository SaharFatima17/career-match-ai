from openai import AsyncOpenAI

from app.core.config import get_settings
from app.rag.prompts import MATCH_EXPLANATION_SYSTEM_PROMPT


class MatchExplanationGenerator:
    async def generate(self, *, title: str, company: str, overlap: list[str], missing: list[str], score: float) -> str:
        settings = get_settings()
        fallback = f"Your {score:.0f}% match for {title} at {company} is driven by {', '.join(overlap) or 'your transferable experience'}. Focus on building {', '.join(missing) or 'the role-specific context'} to strengthen your application."
        if not settings.openai_api_key:
            return fallback
        client = AsyncOpenAI(
            api_key=settings.openai_api_key,
            base_url="https://api.groq.com/openai/v1"
        )
        response = await client.chat.completions.create(
            model=settings.openai_chat_model,
            temperature=0.2,
            messages=[
                {"role": "system", "content": MATCH_EXPLANATION_SYSTEM_PROMPT},
                {"role": "user", "content": f"Job: {title} at {company}. Score: {score:.0f}. Matching skills: {overlap}. Missing skills: {missing}."},
            ],
        )
        return response.choices[0].message.content or fallback