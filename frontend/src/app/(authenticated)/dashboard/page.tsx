import Link from "next/link";
import { AppShell } from "@/components/shared/app-shell";
export default function DashboardPage() { return <AppShell><section className="card"><p className="muted">Career intelligence workspace</p><h1>Find your next best role.</h1><p>Build your profile once, then let Career Match AI identify roles that align with your skills and explain exactly what to improve.</p><div style={{display:"flex",gap:12}}><Link className="button" href="/profile">Build profile</Link><Link className="button-secondary" href="/matches">View matches</Link></div></section></AppShell>; }
