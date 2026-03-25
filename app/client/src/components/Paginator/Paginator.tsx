import styles from "./Paginator.module.css";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import classNames from "classnames";
import { PiCaretLeftBold } from "react-icons/pi";
import { PiCaretRightBold } from "react-icons/pi";

type PaginatorProps = {
    totalPages: number;
    page: number;
};

export const Paginator = ({ totalPages, page }: PaginatorProps) => {
    const searchParams = useSearchParams();
    const query = searchParams.get("q") as string;

    const pageIndices = Array.from(
        { length: totalPages },
        (_, index) => index + 1
    );

    return totalPages > 1 ? (
        <section className={styles.paginator}>
            <header>Page:</header>
            {page > 1 && (
                <Link href={`/search?q=${query}&p=${page - 1}`}>
                    <PiCaretLeftBold />
                    prev
                </Link>
            )}
            <ul>
                {pageIndices.map((index) => (
                    <li
                        key={index}
                        className={classNames({
                            [styles.current!]: index === page,
                        })}>
                        <Link href={`/search?q=${query}&p=${index}`}>
                            {index}
                        </Link>
                    </li>
                ))}
            </ul>
            {page < totalPages && (
                <Link href={`/search?q=${query}&p=${page + 1}`}>
                    next <PiCaretRightBold />{" "}
                </Link>
            )}
        </section>
    ) : (
        <></>
    );
};
