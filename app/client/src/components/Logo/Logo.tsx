import styles from "./Logo.module.css";
import classNames from "classnames";
import Link from "next/link";

type LogoProps = {
    big?: boolean;
};

export const Logo = ({ big = false }: LogoProps) => {
    return (
        <section className={classNames(styles.logo, { [styles.big!]: big })}>
            <Link href="/">Woowle</Link>
        </section>
    );
};
