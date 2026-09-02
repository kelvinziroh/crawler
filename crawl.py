from urllib.parse import urlsplit, urljoin
from bs4 import BeautifulSoup, Tag
from typing import TypedDict
import requests
import aiohttp
import asyncio

class AsyncCrawler():
    def __init__(
        self,
        base_url,
        max_concurrency,
        max_pages,
    ):
        self.base_url = base_url
        self.base_domain = urlsplit(base_url).netloc
        self.page_data = {}
        self.lock = asyncio.Lock()
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.session = aiohttp.ClientSession()
        self.max_pages = max_pages
        self.max_pages_reached = False


    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    async def add_page_visit(self, url):
        normalized_url = normalize_url(url)

        async with self.lock:
            if normalized_url in self.page_data:
                return False

            if len(self.page_data) >= self.max_pages:
                if not self.max_pages_reached:
                    self.max_pages_reached = True
                    print("Reached maximum number of pages to crawl.")

                return False

            self.page_data[normalized_url] = None

            return True

    async def get_html(self, url):
        try:
            async with self.session.get(url, headers={"User-Agent": "BootCrawler/1.0"}) as resp:

                if resp.status >= 400:
                    raise Exception(
                        f"HTTP error: {resp.status} {resp.reason}"
                    )

                content_type = resp.headers.get("content-type", "")

                if "text/html" not in content_type:
                    raise Exception(
                        f"non-HTML response: {content_type}"
                    )

                return await resp.text()
        except aiohttp.ClientError as e:
            raise Exception(f"network error while fetching {url}") from e


    async def crawl_page(self, current_url):
        # Crawl pages belonging to the same domain
        if urlsplit(current_url).netloc != self.base_domain:
            return

        # Don't crawl the same page twice
        should_visit = await self.add_page_visit(current_url)

        if not should_visit:
            return

        # print(f"Crawling page: {current_url}...")

        try:
            async with self.semaphore:
                html = await self.get_html(current_url)

            data = extract_page_data(html, current_url)

            # store the actual page data
            normalized_url = normalize_url(current_url)
            self.page_data[normalized_url] = data

            # Crawl outgoing links
            tasks = [
                asyncio.create_task(self.crawl_page(url))
                for url in data["outgoing_links"]
            ]

            await asyncio.gather(*tasks)
        except Exception as e:
            print(f"Error crawling {current_url}: {e}")

    async def crawl(self):
        await self.crawl_page(self.base_url)
        return self.page_data


class PageData(TypedDict):
    url: str
    heading: str
    first_paragraph: str
    outgoing_links: list[str]
    image_urls: list[str]


async def crawl_site_async(base_url, max_concurrency, max_pages):
    async with AsyncCrawler(base_url, max_concurrency, max_pages) as crawler:
        return await crawler.crawl()


def extract_page_data(html: str, page_url: str) -> PageData:
    return {
        "url": normalize_url(page_url),
        "heading": get_heading_from_html(html),
        "first_paragraph": get_paragraph_from_html(html),
        "outgoing_links": get_urls_from_html(html, page_url),
        "image_urls": get_images_from_html(html, page_url),
    }

def normalize_url(url: str) -> str:
    parsed = urlsplit(url)
    netloc = parsed.netloc
    path = parsed.path.rstrip("/")
    if path:
        return f"{netloc}{path}"
    return netloc


def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    h_tag = soup.find("h1") or soup.find("h2")
    return h_tag.get_text(strip=True) if isinstance(h_tag, Tag) else ""


def get_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    main_section = soup.find("main")
    if isinstance(main_section, Tag):
        first_p = main_section.find("p")
    else:
        first_p = soup.find("p")

    return first_p.get_text(strip=True) if isinstance(first_p, Tag) else ""


def get_urls_from_html(html: str, base_url: str) -> list:
    urls = []
    soup = BeautifulSoup(html, "html.parser")
    elements = soup.find_all("a")

    for element in elements:
        if not isinstance(element, Tag):
            continue
        url = element.get("href")
        if isinstance(url, str) and url:
            try:
                abs_url = urljoin(base_url, url)
                urls.append(abs_url)
            except Exception as e:
                print(f"{str(e)}: {url}")

    return urls


def get_images_from_html(html: str, base_url: str) -> list:
    urls = []
    soup = BeautifulSoup(html, "html.parser")
    elements = soup.find_all("img")

    for element in elements:
        if not isinstance(element, Tag):
            continue
        src = element.get("src")
        if isinstance(src, str) and src:
            try:
                abs_url = urljoin(base_url, src)
                urls.append(abs_url)
            except Exception as e:
                print(f"{str(e)}: {src}")

    return urls
