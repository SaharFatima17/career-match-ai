import Link from "next/link";
import { AuthForm } from "@/components/auth/auth-form";
export default function RegisterPage() { return <><AuthForm mode="register" /><p style={{textAlign:"center"}}>Already have an account? <Link href="/login">Sign in</Link></p></>; }
