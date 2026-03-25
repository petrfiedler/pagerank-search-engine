"use client";

import styles from "./SearchBar.module.css";
import { useRouter } from "next/navigation";
import { MdOutlineSearch } from "react-icons/md";
import { useSearchParams } from "next/navigation";
import { useState } from "react";

export const SearchBar = () => {
    const router = useRouter();

    const searchParams = useSearchParams();
    const initQuery = searchParams.get("q") || "";

    const [query, setQuery] = useState<string>(initQuery);

    const handleSubmit = (e: any) => {
        e.preventDefault();
        const strippedQuery = query.trim();
        if (strippedQuery.length == 0) return;
        router.push(`/search?q=${strippedQuery}`);
    };

    const handleChange = (e: any) => {
        const formQuery = e.target.value || "";
        setQuery(formQuery);
    };

    return (
        <form className={styles.searchForm} onSubmit={handleSubmit}>
            <input
                type="text"
                name="query"
                value={query}
                onChange={handleChange}></input>
            <button type="submit">
                <MdOutlineSearch />
                Search
            </button>
        </form>
    );
};
