# Crawler

A lightweight asynchronous web crawler built with Python, `asyncio`, and `aiohttp`.

The crawler starts from a user-provided URL, follows links to pages on the same domain, and extracts useful information from each HTML page. Crawling is performed asynchronously, with configurable limits for both **concurrent requests** and the **maximum number of pages** to visit.

The crawler generates its results as a `report.json` file.

## Features

* Asynchronous HTTP requests using `aiohttp`
* Configurable maximum request concurrency
* Configurable maximum number of pages to crawl
* Restricts crawling to the starting URL's domain
* Extracts:

  * Page URL
  * First `h1` or `h2` heading
  * First paragraph
  * Outgoing links
  * Image URLs
* Prevents the same page from being crawled more than once
* Produces a JSON report

## Requirements

* Python 3.11+
* [uv](https://docs.astral.sh/uv/) for project and dependency management

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/kelvinziroh/crawler.git
cd crawler
```

### 2. Install dependencies

If the project uses `uv`, install the project dependencies with:

```bash
uv sync
```

### 3. Run the crawler

The program accepts three positional arguments:

```text
uv run main.py <starting-url> <max-concurrency> <max-pages>
```

For example:

```bash
uv run main.py https://learnwebscraping.dev/dashboard 3 20
```

This starts the crawler at `https://learnwebscraping.dev/dashboard`, allows a maximum of **3 concurrent requests**, and crawls at most **20 pages**.

### 4. View the report

After the crawl completes, the program creates a `json` report where each crawled page is stored using its normalized URL as the key. For example:

```json
{
    "learnwebscraping.dev/practice/ecommerce/products/ashenfang-longsword-fan-1001": {
        "url": "https://learnwebscraping.dev/practice/ecommerce/products/ashenfang-longsword-fan-1001/",
        "heading": "Ashenfang Longsword",
        "first_paragraph": "A balanced battlefield blade with a smoldering fuller and leather-wrapped grip.",
        "outgoing_links": [
            "https://learnwebscraping.dev/practice/ecommerce/",
            "https://learnwebscraping.dev/practice/ecommerce/categories/",
            "https://learnwebscraping.dev/practice/ecommerce/categories/longswords/"
        ],
        "image_urls": [
            "https://learnwebscraping.dev/images/catalog/longswords.svg"
        ]
    }
}
```

## Command-Line Arguments

| Argument          | Description                                               |
| ----------------- | --------------------------------------------------------- |
| `starting-url`    | The first page visited by the crawler                     |
| `max-concurrency` | Maximum number of HTTP requests that can run concurrently |
| `max-pages`       | Maximum number of pages the crawler will visit            |

To see the available command-line options:

```bash
uv run main.py --help
```
