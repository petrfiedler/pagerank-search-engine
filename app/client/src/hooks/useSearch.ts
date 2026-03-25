import { useEffect, useState } from "react";
import { SearchResult, SearchResponse } from "@/types";

export const useSearch = (query: string, page: number, limit: number) => {
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);
    const [results, setResults] = useState<SearchResult[]>([]);
    const [total, setTotal] = useState<number>(0);

    useEffect(() => {
        async function fetchSearchResults() {
            setLoading(true);
            try {
                const response = await fetch(
                    `http://localhost:5000/api/search?q=${query}&page=${page}&limit=${limit}`
                );
                if (!response.ok) {
                    throw new Error("Failed to fetch search results");
                }
                const data: SearchResponse = await response.json();
                setResults(data.results);
                setTotal(data.total);
            } catch (error: any) {
                setError(error.message);
            } finally {
                setLoading(false);
            }
        }

        fetchSearchResults();
    }, [query, page, limit]);

    return { loading, error, results, total };
};
