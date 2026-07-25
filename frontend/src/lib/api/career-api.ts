import { apiClient } from "@/lib/api/client";
import type { Match, Profile, TokenResponse } from "@/types/api";

export const careerApi = {
  login: (email: string, password: string) => apiClient<TokenResponse>("/auth/login", { method: "POST", body: JSON.stringify({ email, password }) }),
  register: (full_name: string, email: string, password: string) => apiClient<TokenResponse>("/auth/register", { method: "POST", body: JSON.stringify({ full_name, email, password }) }),
  getProfile: () => apiClient<Profile>("/profile/me"),
  saveProfile: (profile: Profile) => apiClient<Profile>("/profile/me", { method: "PUT", body: JSON.stringify(profile) }),
  getMatches: () => apiClient<Match[]>("/matches"),
  refreshMatches: () => apiClient<Match[]>("/matches/refresh", { method: "POST" })
};
