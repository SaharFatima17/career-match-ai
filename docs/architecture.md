# Architecture

The system is a monorepo with a Next.js user interface and a FastAPI API. HTTP routes are thin orchestration layers; business operations belong in services; database reads and writes belong in repositories; and LLM-specific behavior is isolated in `backend/app/rag`.

PostgreSQL stores transactional data, with pgvector enabled for future semantic retrieval. Authentication uses short-lived signed JWT access tokens. The matching service first produces deterministic skill-overlap scores, then uses the RAG workflow only for user-facing explanations.
