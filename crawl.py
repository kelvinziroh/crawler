from urllib.parse import urlsplit, urljoin
from bs4 import BeautifulSoup, Tag
from typing import TypedDict
import requests

class PageData(TypedDict):
    url: str
    heading: str
    first_paragraph: str
    outgoing_links: list[str]
    image_urls: list[str]


def get_html(url):
    try:
        r = requests.get(url, headers={"User-Agent": "BootCrawler/1.0"})
    except Exception as e:
        raise Exception(f"network error while fetching {url}: {e}")
    if r.status_code >= 400:
        raise Exception(f"HTTP error: {r.status_code} {r.reason}")

    content_type = r.headers.get("content-type", "")
    if "text/html" not in r.headers["content-type"]:
        raise Exception(f"non-HTML response: {content_type}")

    return r.text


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
