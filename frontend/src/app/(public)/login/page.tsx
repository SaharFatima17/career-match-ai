import Link from "next/link";
import { AuthForm } from "@/components/auth/auth-form";
export default function LoginPage() { return <><AuthForm mode="login" /><p style={{textAlign:"center"}}>New here? <Link href="/register">Create an account</Link></p></>; }
