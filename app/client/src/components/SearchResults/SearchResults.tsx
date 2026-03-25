"use client";

import styles from "./SearchResults.module.css";
import { useSearchParams } from "next/navigation";
import { SearchResultsItem } from "@/components/SearchResultsItem";
import { useSearch } from "@/hooks/useSearch";
import { SearchResult } from "@/types";
import { Paginator } from "@/components/Paginator";
import { PiSmileySad } from "react-icons/pi";
import { Loading } from "@/components/Loading";

export const SearchResults = () => {
    const DEFAULT_PAGE = 1;
    const PAGE_LIMIT = 5;
    const searchParams = useSearchParams();
    const query = searchParams.get("q") as string;
    const pageString = searchParams.get("p") || DEFAULT_PAGE.toString();
    const page = parseInt(pageString, 10);

    const { loading, error, results, total } = useSearch(
        query,
        page,
        PAGE_LIMIT
    );

    const totalPages = Math.ceil(total / PAGE_LIMIT);

    return (
        <section className={styles.searchResults}>
            {loading ? (
                <Loading appearance="main"></Loading>
            ) : error ? (
                <p>error: {error}</p>
            ) : (
                <>
                    <h1>Search results for {query}:</h1>
                    {page > 1 && <section>{`page ${page}`}</section>}
                    {totalPages > 0 ? (
                        <ul>
                            {results.map((result: SearchResult) => (
                                <SearchResultsItem
                                    key={result.url}
                                    data={result}
                                />
                            ))}
                        </ul>
                    ) : (
                        <p className={styles.noResults}>
                            <PiSmileySad /> No results.
                        </p>
                    )}
                    <Paginator totalPages={totalPages} page={page} />
                </>
            )}
        </section>
    );
};
