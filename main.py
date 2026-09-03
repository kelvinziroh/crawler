import sys
import asyncio
import argparse
from crawl import crawl_site_async
from json_report import write_json_report
from urllib.parse import urlsplit

async def main():
    args = parse_arguments()

    print(f"starting crawl of: {args.base_url}...")

    page_data = await crawl_site_async(
        args.base_url,
        args.max_concurrency,
        args.max_pages,
    )

    write_json_report(page_data)
    print(f"\nFound {len(page_data)} pages")

    sys.exit(0)


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Asynchronously crawl a website."
    )

    parser.add_argument(
        "base_url",
        type=valid_url,
        help="The starting URL for the crawler."
    )

    parser.add_argument(
        "max_concurrency",
        type=positive_int,
        help="Maximum number of concurrent requests."
    )

    parser.add_argument(
        "max_pages",
        type=positive_int,
        help="Maximum number of pages to crawl."
    )

    return parser.parse_args()


def positive_int(value):
    value = int(value)

    if value <= 0:
        raise argparse.ArgumentTypeError(
            "must be a positive integer"
        )

    return value


def valid_url(url):
    parsed = urlsplit(url)

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise argparse.ArgumentTypeError(
            "must be a valid HTTP or HTTPS URL"
        )

    return url

if __name__ == "__main__":
    asyncio.run(main())
