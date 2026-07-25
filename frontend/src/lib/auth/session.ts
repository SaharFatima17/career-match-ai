import type { TokenResponse } from "@/types/api";

const TOKEN_KEY = "career_match_token";
const USER_KEY = "career_match_user";

export function saveSession(session: TokenResponse): void { localStorage.setItem(TOKEN_KEY, session.access_token); localStorage.setItem(USER_KEY, JSON.stringify(session.user)); }
export function getToken(): string | null { return typeof window === "undefined" ? null : localStorage.getItem(TOKEN_KEY); }
export function clearSession(): void { localStorage.removeItem(TOKEN_KEY); localStorage.removeItem(USER_KEY); }
