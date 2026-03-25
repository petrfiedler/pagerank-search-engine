export type SearchResult = {
    title: string;
    url: string;
    description: string;
    pageRank: number;
    querySimilarity: number;
    totalScore: number;
};

export type SearchResponse = {
    total: number;
    results: SearchResult[];
};
