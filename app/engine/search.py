from whoosh.index import create_in, Index, open_dir
from whoosh.fields import Schema, TEXT, ID
from whoosh.qparser import QueryParser
import whoosh
from pathlib import Path
from Page import Page
from config import INDEX_DIR, DATA_DIR, CACHE_DIR, RANK_WEIGHT
from page_rank import get_page_rank
import hashlib
import os
import pickle
import Printer


def create_index(dir: Path = INDEX_DIR) -> Index:
    schema = Schema(title=TEXT(stored=True),
                    id=ID(stored=True),
                    text=TEXT)
    if not dir.exists():
        dir.mkdir()

    # clear the directory before creating a new index
    for file in dir.iterdir():
        file.unlink()
    ix = create_in(dir, schema)
    return ix


def write_index(ix: Index, data_dir: Path = DATA_DIR) -> None:
    writer = ix.writer()
    pages = Page.in_dir(data_dir)
    for page in pages:
        writer.add_document(title=page.title,
                            id=page.id,
                            text=page.text)
    writer.commit()


def search_index(query: str, dir: Path = INDEX_DIR) -> dict[str, float]:
    try:
        ix = open_dir(dir)
    except FileNotFoundError:
        return {}
    except whoosh.index.EmptyIndexError:
        return {}

    parser = QueryParser("text", ix.schema)
    with ix.searcher() as searcher:
        parsed_query = parser.parse(query)
        results = searcher.search(parsed_query, limit=None)
        output = {}
        if len(results) == 0:
            return output
        max_score = max(result.score for result in results)
        min_score = min(result.score for result in results)
        if max_score == 0:
            return output
        for result in results:
            output[result['id']] = (result.score - min_score) / max_score
    return output


def total_scores(ranks: dict[str, float],
                 search_results: dict[str, float],
                 rank_weight: float = RANK_WEIGHT) -> dict[str, float]:
    if len(search_results) == 0:
        return {}
    output = {}
    for id, query_similarity in search_results.items():
        rank = ranks.get(id, 0)
        output[id] = rank_weight * rank + (1 - rank_weight) * query_similarity
    max_score = max(output.values())
    for id in output.keys():
        output[id] /= max_score
    return output


def query_hash(query: str) -> str:
    return hashlib.sha1(query.encode()).hexdigest()


def save_to_cache(query: str, search_results: list[dict]) -> None:
    if not os.path.exists(CACHE_DIR):
        os.makedirs(CACHE_DIR)

    hash = query_hash(query)
    cache_file = os.path.join(CACHE_DIR, hash)

    with open(cache_file, 'wb') as f:
        pickle.dump(search_results, f)


def empty_cache() -> None:
    if not os.path.exists(CACHE_DIR):
        return

    files = os.listdir(CACHE_DIR)

    for file in files:
        file_path = os.path.join(CACHE_DIR, file)
        try:
            if os.path.isfile(file_path):
                os.unlink(file_path)
        except Exception as e:
            print(f"Failed to delete {file_path}: {e}")


def first_search_by_query(query: str, limit: int, cache: bool,
                          printer: Printer) -> list[dict]:
    printer.print("SEARCHING INDEX")
    search_results = search_index(query)

    printer.print("GETTING PAGE RANK")
    ranks = get_page_rank()

    printer.print("GETTING TOTAL SCORES")
    final_results = total_scores(ranks, search_results)

    printer.print("GETTING ALL PAGES")
    pages = [Page.by_id(id) for id in final_results.keys()]

    printer.print("GETTING SEARCH RESULTS")
    search_results = [{
        "title": page.title,
        "url": page.url,
        "description": page.text[:200] + '...',
        "pageRank": ranks[page.id],
        "querySimilarity": search_results[page.id],
        "totalScore": final_results[page.id]
    } for page in pages]

    printer.print("SORTING SEARCH RESULTS")
    search_results = sorted(
        search_results,
        key=lambda x: x['totalScore'],
        reverse=True)[:limit]

    if cache:
        printer.print("SAVING TO CACHE")
        save_to_cache(query, search_results)

    return search_results


def search_cache(query: str) -> dict:
    hash = query_hash(query)

    if not os.path.exists(CACHE_DIR):
        os.makedirs(CACHE_DIR)

    cache_file = os.path.join(CACHE_DIR, hash)

    if os.path.exists(cache_file):
        with open(cache_file, 'rb') as f:
            search_results = pickle.load(f)
        return {'hit': True, 'search_results': search_results}
    else:
        return {'hit': False, 'search_results': None}


def search_by_query(query: str, limit: int, printer: Printer,
                    cache: bool = True) -> list[dict]:
    if cache:
        cache_response = search_cache(query)
        if cache_response['hit']:
            printer.print('CACHE HIT!')
            return cache_response['search_results']
        printer.print('CACHE MISS')

    return first_search_by_query(query, limit, cache, printer)


if __name__ == '__main__':
    ix = create_index()
    write_index(ix)
