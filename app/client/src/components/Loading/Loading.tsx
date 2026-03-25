import { AiOutlineLoading } from "react-icons/ai";
import styles from "./Loading.module.css";
import classNames from "classnames";

type LoadingProps = {
    appearance?: "default" | "main";
};

export const Loading = ({ appearance }: LoadingProps) => (
    <section
        className={classNames(styles.loading, {
            [styles.main!]: appearance === "main",
        })}
        role="status"
        title="loading">
        <AiOutlineLoading className={styles.wheel} />
    </section>
);
