"use client";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { clearSession } from "@/lib/auth/session";
export function AppShell({ children }: { children: React.ReactNode }) { const router = useRouter(); return <><header style={{ background: "#102a43", color: "white" }}><nav className="shell" style={{ display:"flex", gap:20, alignItems:"center", paddingTop:16, paddingBottom:16 }}><strong>Career Match AI</strong><Link href="/dashboard">Dashboard</Link><Link href="/profile">Profile</Link><Link href="/matches">Matches</Link><button className="button-secondary" style={{ marginLeft:"auto" }} onClick={() => { clearSession(); router.push("/login"); }}>Sign out</button></nav></header><main className="shell">{children}</main></>; }
