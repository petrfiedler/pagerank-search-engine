import scrapy
import lxml.etree
import lxml.html
from Page import Page
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule
from scrapy.crawler import CrawlerRunner
from multiprocessing import Process, Queue
from twisted.internet import reactor
from bs4 import BeautifulSoup
from pathlib import Path
import shutil
from config import DATA_DIR, CACHE_DIR, INDEX_DIR, PAGE_RANK_FILE


class Crawler(CrawlSpider):
    name = 'crawler'

    def __init__(self, start_url, rule_regex, size_limit, *args, **kwargs):
        self.rule_regex = rule_regex
        self.extractor = LinkExtractor(allow=[rule_regex])
        self.rules = (
            Rule(LinkExtractor(allow=[rule_regex]),
                 callback='parse_item', follow=True
                 ),
        )
        super(Crawler, self).__init__(*args, **kwargs)
        self.start_urls = [start_url]
        self.size_limit = size_limit
        self.crawled_count = 0

    def parse_html(self, html):
        # https://stackoverflow.com/questions/17721782/is-it-possible-for-scrapy-to-get-plain-text-from-raw-html-data
        root = lxml.html.fromstring(html)
        # optionally remove tags that are not usually rendered in browsers
        # javascript, HTML/HEAD, comments
        lxml.etree.strip_elements(root, lxml.etree.Comment, "script", "head")
        # complete text
        return lxml.html.tostring(root, method="text", encoding='unicode')

    def parse_item(self, response):
        if self.size_limit > 0 and self.crawled_count >= self.size_limit:
            raise scrapy.exceptions.CloseSpider('Reached size limit')
        self.crawled_count += 1
        links = self.extractor.extract_links(response)
        title = response.xpath('//title/text()').get()
        soup = BeautifulSoup(response.body, features='lxml')
        paragraphs = [p.text for p in soup.select('p')]
        text = '\n'.join(paragraphs)
        outlinks = [Page.get_hash(link.url) for link in links]
        page = Page(title, response.url, text, outlinks)
        # scrapy filters duplicate requests by default
        page.save()
        self.logger.info("Saved %s", response.url)
        self.logger.info("ID: %s", page.id)
        # Follow links recursively
        for link in links:
            yield scrapy.Request(url=link.url, callback=self.parse_item)


def remove_file(path: Path) -> None:
    if not path.exists():
        return

    if path.is_dir():
        shutil.rmtree(path)
    else:
        path.unlink()


def empty_directory(path: Path) -> None:
    if not path.exists():
        return

    try:
        for item in path.iterdir():
            remove_file(item)
    except Exception as e:
        print(f"An error occurred while emptying directory '{path}': {e}")


def clear_old_data() -> None:
    empty_directory(DATA_DIR)
    empty_directory(INDEX_DIR)
    empty_directory(Path(CACHE_DIR))
    remove_file(PAGE_RANK_FILE)


# https://stackoverflow.com/questions/41495052/scrapy-reactor-not-restartable
def crawl(start_url: str,
          rule_regex: str,
          depth_limit: float = float('inf'),
          size_limit: float = float('inf')) -> None:
    clear_old_data()

    settings: dict[str, str | int] = {
        'LOG_LEVEL': 'INFO'
    }
    if size_limit <= 0 or depth_limit <= 0:
        raise ValueError("Size limit and depth limit must be greater than 0")
    # https://docs.scrapy.org/en/latest/topics/settings.html?highlight=settings#depth-limit
    if depth_limit == float('inf'):
        settings['DEPTH_LIMIT'] = 0
    else:
        settings['DEPTH_LIMIT'] = int(depth_limit)

    def f(q):
        try:
            runner = CrawlerRunner(settings=settings)
            deferred = runner.crawl(
                Crawler,
                start_url=start_url,
                rule_regex=rule_regex,
                size_limit=size_limit)
            deferred.addBoth(lambda _: reactor.stop())
            reactor.run()
            q.put(None)
        except Exception as e:
            q.put(e)

    q = Queue()
    p = Process(target=f, args=(q,))
    p.start()
    result = q.get()
    p.join()

    if result is not None:
        raise result


if __name__ == '__main__':
    START_URL = 'https://en.wikipedia.org/wiki/Cox%E2%80%93Zucker_machine'
    # sources:
    #  - https://en.wikipedia.org/wiki/Wikipedia:Namespace
    #  - https://en.wikipedia.org/wiki/Help:URL
    # ':' is a namespace separator, articles are not in a namespace
    ARTICLE_REGEX = '/wiki/:?[^:]*$'
    MAX_DEPTH = 1

    crawl(START_URL, ARTICLE_REGEX, depth_limit=1, size_limit=10)
