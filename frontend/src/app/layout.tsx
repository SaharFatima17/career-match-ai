import type { Metadata } from "next";
import { QueryProvider } from "@/providers/query-provider";
import "@/styles/globals.css";
export const metadata: Metadata = { title: "Career Match AI", description: "AI-powered job matching" };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en"><body><QueryProvider>{children}</QueryProvider></body></html>; }
