import styles from "./SearchResultsItem.module.css";
import { SearchResult } from "@/types";
import Link from "next/link";
import { useDevMode } from "@/contexts/devModeContext";

type SearchResultsItemProps = {
    data: SearchResult;
};

export const SearchResultsItem = ({ data }: SearchResultsItemProps) => {
    const shortenedDescription = data.description;
    const round = (number: number, decimals: number) => {
        return number.toFixed(decimals);
    };
    const { isDevMode } = useDevMode();

    return (
        <li className={styles.resultsItem}>
            <Link href={data.url} target="_blank">
                <ul>
                    <li className={styles.title}>{data.title}</li>
                    <li className={styles.url}>{data.url}</li>
                    <li className={styles.description}>
                        {shortenedDescription}
                    </li>
                    {isDevMode && (
                        <dl>
                            <dt>Page rank</dt>
                            <dd>{round(data.pageRank, 5)}</dd>

                            <dt>Query similarity</dt>
                            <dd>{round(data.querySimilarity, 3)}</dd>

                            <dt>Total score</dt>
                            <dd>{round(data.totalScore, 3)}</dd>
                        </dl>
                    )}
                </ul>
            </Link>
        </li>
    );
};
