from urllib.parse import urlsplit
from bs4 import BeautifulSoup, Tag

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
