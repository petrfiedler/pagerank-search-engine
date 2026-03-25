import Link from "next/link";
import { SearchResults } from "@/components/SearchResults";
import { SearchBar } from "@/components/SearchBar";
import { Logo } from "@/components/Logo";
import styles from "./search.module.css";

export default function Search() {
    return (
        <main className={styles.main}>
            <section className={styles.centerContent}>
                <Logo />
                <SearchBar />
            </section>
            <SearchResults />
        </main>
    );
}
