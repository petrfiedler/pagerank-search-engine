"use client";

import styles from "./CrawlerForm.module.css";
import { useState } from "react";
import { Loading } from "@/components/Loading";

export const CrawlerForm = () => {
    const [crawlerBusy, setCrawlerBusy] = useState<boolean>(false);
    const [startingUrl, setStartingUrl] = useState<string>("");
    const [maxDepth, setMaxDepth] = useState<string>("");
    const [maxPages, setMaxPages] = useState<string>("");
    const [urlRegex, setUrlRegex] = useState<string>("");
    const [responseMessage, setResponseMessage] = useState<string>("");
    const [errorMessage, setErrorMessage] = useState<string>("");

    const handleSubmit = async (e: any) => {
        e.preventDefault();
        setCrawlerBusy(true);
        setErrorMessage("");
        setResponseMessage("");
        try {
            const response = await fetch("http://localhost:5000/api/crawler", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    starting_url: startingUrl,
                    max_depth: parseInt(maxDepth),
                    max_pages: parseInt(maxPages),
                    url_regex: urlRegex,
                }),
            });
            const data = await response.json();

            setCrawlerBusy(false);

            if (response.ok) {
                setResponseMessage(data.message);
                setErrorMessage("");
            } else {
                setErrorMessage(data.error);
                setResponseMessage("");
            }
        } catch (error: any) {
            console.error("Error:", error);
            setErrorMessage(error.message);
            setCrawlerBusy(false);
        }
    };

    return (
        <form className={styles.form} onSubmit={handleSubmit}>
            <h2>Crawler</h2>

            <label>
                Starting URL:
                <input
                    type="text"
                    value={startingUrl}
                    onChange={(e) => setStartingUrl(e.target.value)}
                    required
                />
            </label>
            <label>
                Max Depth:
                <input
                    type="number"
                    value={maxDepth}
                    onChange={(e) => setMaxDepth(e.target.value)}
                />
            </label>
            <label>
                Max Pages:
                <input
                    type="number"
                    value={maxPages}
                    onChange={(e) => setMaxPages(e.target.value)}
                />
            </label>
            <label>
                URL Regex:
                <input
                    type="text"
                    value={urlRegex}
                    onChange={(e) => setUrlRegex(e.target.value)}
                />
            </label>
            <button type="submit" disabled={crawlerBusy}>
                {crawlerBusy ? <Loading /> : "Crawl"}
            </button>
            {responseMessage && (
                <p className={styles.response}>{responseMessage}</p>
            )}
            {errorMessage && <p className={styles.error}>{errorMessage}</p>}
            {crawlerBusy && <p>Crawling the web... This will take a while.</p>}
        </form>
    );
};
