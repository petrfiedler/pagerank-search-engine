from Page import Page
import numpy as np
from scipy.sparse import dok_array
from config import DATA_DIR, PAGE_RANK_FILE


def neighbour_matrix(pages: list[Page]) -> dok_array:
    indeces = {page.id: i for i, page in enumerate(pages)}
    n = len(pages)
    H = dok_array((n, n))
    for i, page in enumerate(pages):
        m = len(page.outlinks)
        for link in page.outlinks:
            if link in indeces:
                H[i, indeces[link]] += 1 / m
    return H


def calculate_page_rank(pages: list[Page],
                        alpha: float = 0.85,
                        max_iter: int = 50) -> None:
    # https://moodle-vyuka.cvut.cz/pluginfile.php/780697/mod_page/content/57/support/BIVWM_lecture04.pdf
    n = len(pages)
    H = neighbour_matrix(pages)
    ranks = np.ones(n) / n
    a = np.array([int(len(page.outlinks) == 0) for page in pages])
    for _ in range(max_iter):
        ranks = alpha * ranks.T @ H + (alpha * ranks.T @ a + (1 - alpha)) / n

    # normalize ranks
    min_rank = np.min(ranks)
    max_rank = np.max(ranks)
    range_rank = max_rank - min_rank
    if range_rank != 0:
        ranks = (ranks - min_rank) / range_rank
    else:
        ranks *= 0
    ranks = {page.id: rank for page, rank in zip(pages, ranks)}

    with open(PAGE_RANK_FILE, 'w') as f:
        for id, rank in ranks.items():
            f.write(f"{id}: {rank}\n")


def get_page_rank() -> dict[str, float]:
    try:
        with open(PAGE_RANK_FILE, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        return {}
    ranks = {}
    for line in lines:
        id, rank = line.split(':')
        ranks[id] = float(rank)
    return ranks


if __name__ == "__main__":
    dir = DATA_DIR
    pages = Page.in_dir(DATA_DIR)
    calculate_page_rank(pages)
    for page, rank in get_page_rank().items():
        title = Page.by_id(page).title
        print(f"{title}: {rank:.4f}")
