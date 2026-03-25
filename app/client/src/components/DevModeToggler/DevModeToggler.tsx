"use client";

import styles from "./DevModeToggler.module.css";
import { useDevMode } from "@/contexts/devModeContext";

export const DevModeToggler = () => {
    const { isDevMode, toggleDevMode } = useDevMode();

    return (
        <section className={styles.toggler}>
            <label>
                <input
                    type="checkbox"
                    checked={isDevMode}
                    onChange={toggleDevMode}></input>
                <section className={styles.toggleCircleWrapper}>
                    <section className={styles.toggleCircle}></section>
                </section>
                <section className={styles.toggleText}>dev mode</section>
            </label>
        </section>
    );
};
