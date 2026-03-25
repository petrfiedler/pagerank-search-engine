from flask import Flask, jsonify, request
from flask_cors import CORS
import Crawler
from Page import Page
from Printer import Printer
from scrapy.utils.log import configure_logging
from search import search_by_query, create_index, write_index
from page_rank import calculate_page_rank
from config import PAGE_LIMIT, VERBOSE_DEFAULT, USE_CACHE
import argparse

app = Flask(__name__)
# enable cross-origin resource sharing (client and engine both on localhost)
CORS(app)

configure_logging()

printer = Printer(VERBOSE_DEFAULT)


@app.route('/api/search', methods=['GET'])
def search():
    query = request.args.get('q')
    page = int(request.args.get('page', 1))
    result_limit_per_page = int(request.args.get('limit', 10))

    if query is None or len(query) == 0:
        return jsonify({'error': 'Query parameter "q" is required.'}), 400

    printer.print(f"SEARCHING FOR \'{query}\'")
    search_results = search_by_query(
        query,
        PAGE_LIMIT * result_limit_per_page,
        printer,
        cache=USE_CACHE
    )

    printer.print("PAGINATING")
    total_results = len(search_results)
    start_index = (page - 1) * result_limit_per_page
    end_index = min(start_index + result_limit_per_page, total_results)
    paginated_results = search_results[start_index:end_index]

    printer.print("GENERATING RESPONSE")
    response = {
        "total": total_results,
        "results": paginated_results
    }

    printer.print("SENDING RESPONSE")
    return jsonify(response)


@app.route('/api/crawler', methods=['POST'])
def crawl():
    data = request.json
    starting_url = data.get('starting_url')
    max_depth = data.get('max_depth')
    max_pages = data.get('max_pages')
    url_regex = data.get('url_regex')

    if max_depth is None:
        max_depth = float('inf')
    if max_pages is None:
        max_pages = float('inf')
    if url_regex is None or len(url_regex) == 0:
        url_regex = '.*'

    if max_depth <= 0:
        return jsonify({'error': 'Maximum depth must be greater than 0.'}), 400
    if max_pages <= 0:
        return jsonify({'error': 'Maximum pages must be greater than 0.'}), 400

    printer.print("CRAWLING")
    Crawler.crawl(starting_url, url_regex, max_depth, max_pages)

    printer.print("CALCULING PAGE RANK")
    calculate_page_rank(Page.in_dir())

    printer.print("CREATING INDEX")
    ix = create_index()

    printer.print("WRITING INDEX")
    write_index(ix)

    printer.print("CRAWLING COMPLETED SUCCESSFULLY")
    return jsonify({'message': 'Crawling completed successfully.'}), 200


if __name__ == '__main__':
    parser = argparse.ArgumentParser()

    parser.add_argument('--verbose', type=str, default='true',
                        help='Enable verbose mode')

    args = parser.parse_args()

    verbose = args.verbose.lower() == 'true'
    printer.set_verbose(verbose)

    app.run(debug=True)
