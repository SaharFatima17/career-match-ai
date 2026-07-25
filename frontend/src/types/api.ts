export interface User { id: string; email: string; full_name: string; is_active: boolean }
export interface TokenResponse { access_token: string; token_type: "bearer"; user: User }
export interface Profile { headline: string | null; years_experience: number; skills: string[]; preferences: Record<string, unknown>; summary: string | null }
export interface Job { id: string; title: string; company: string; location: string; employment_type: string; description: string; required_skills: string[]; salary_min: number | null; salary_max: number | null; is_active: boolean }
export interface Match { id: string; score: number; ranking: number; skill_overlap: string[]; missing_skills: string[]; explanation: string; job: Job }
