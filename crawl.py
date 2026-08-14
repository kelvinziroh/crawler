from urllib.parse import urlsplit, urljoin
from bs4 import BeautifulSoup, Tag
from typing import TypedDict

class PageData(TypedDict):
    url: str
    heading: str
    first_paragraph: str
    outgoing_links: list[str]
    image_urls: list[str]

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
    if soup.h1:
        return soup.h1.text
    elif soup.h2:
        return soup.h2.text
    else:
        return ""

def get_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    if soup.main and soup.main.p:
        return soup.main.p.text
    elif soup.p:
        return soup.p.text
    else:
        return ""


def get_urls_from_html(html: str, base_url: str) -> list:
    soup = BeautifulSoup(html, "html.parser")
    elements = soup.find_all("a")
    abs_urls = []
    for element in elements:
        rel_url = element.get("href")
        abs_url = urljoin(base_url, rel_url)
        abs_urls.append(abs_url)
    return abs_urls


def get_images_from_html(html: str, base_url: str) -> list:
    soup = BeautifulSoup(html, "html.parser")
    elements = soup.find_all("img")
    abs_img_urls = []
    for element in elements:
        rel_url = element.get("src")
        abs_url = urljoin(base_url, rel_url)
        abs_img_urls.append(abs_url)
    return abs_img_urls
