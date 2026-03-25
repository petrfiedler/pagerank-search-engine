import { SearchBar } from "@/components/SearchBar";
import { Logo } from "@/components/Logo";
import Link from "next/link";
import styles from "./app.module.css";

export default function Home() {
    return (
        <main className={styles.main}>
            <Logo big={true} />
            <SearchBar />
            <Link href="/administration" className={styles.adminLink}>
                administration
            </Link>
        </main>
    );
}
