"use client";

import { Logo } from "@/components/Logo";
import { CrawlerForm } from "@/components/CrawlerForm";
import { useState } from "react";
import styles from "./administration.module.css";

export default function Administration() {
    const [authenticated, setAuthenticated] = useState<boolean>(false);
    const [wrongPassword, setWrongPassword] = useState<boolean>(false);
    const password = "1234";

    const handleSubmit = (e: any) => {
        e.preventDefault();
        const typedPassword = e.target.password.value;
        if (typedPassword === password) {
            setAuthenticated(true);
        } else {
            setWrongPassword(true);
        }
    };

    return (
        <main className={styles.main}>
            <Logo />
            <h1>Administration</h1>

            <section className={styles.centerContent}>
                {authenticated ? (
                    <CrawlerForm />
                ) : (
                    <form className={styles.form} onSubmit={handleSubmit}>
                        <h2>Password:</h2>
                        <input type="password" name="password" required></input>
                        <button type="submit">Authenticate</button>
                        {wrongPassword && (
                            <p className={styles.error}>Wrong password.</p>
                        )}
                    </form>
                )}
            </section>
        </main>
    );
}
