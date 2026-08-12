from urllib.parse import urlsplit

def normalize_url(url: str) -> str:
    parsed = urlsplit(url)
    netloc = parsed.netloc
    path = parsed.path.rstrip("/")
    if path:
        return f"{netloc}{path}"
    return netloc
