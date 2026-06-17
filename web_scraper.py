"""
=====================================================================
 PROJECT       : Web Scraper (BeautifulSoup)
 INTERN ID     : CITS4010
 INTERN NAME   : Raziq Saifi
 DURATION      : 4 Weeks
 DESCRIPTION   : A Python web scraper that extracts quotes, authors
                 and tags from a webpage and saves the result to a
                 CSV file. Works against:
                   1) A LIVE website (e.g. https://quotes.toscrape.com)
                   2) A LOCAL HTML file (offline/demo mode) - useful
                      for testing without an internet connection.
=====================================================================
"""

import csv
import argparse
import requests
from bs4 import BeautifulSoup


def fetch_html(source):
    """
    Return raw HTML text from either a URL (http/https) or a local file path.
    This makes the scraper flexible: it can hit a real website, or be
    tested offline against a saved HTML page.
    """
    if source.startswith("http://") or source.startswith("https://"):
        headers = {"User-Agent": "Mozilla/5.0 (Educational Scraper Bot)"}
        response = requests.get(source, headers=headers, timeout=10)
        response.raise_for_status()   # raises an error for bad status codes (404, 500, etc.)
        return response.text
    else:
        # Treat the source as a local file path
        with open(source, "r", encoding="utf-8") as f:
            return f.read()


def parse_quotes(html_content):
    """
    Parse the HTML and pull out every quote block.
    Returns a list of dictionaries: {text, author, tags}
    NOTE: This selector structure matches https://quotes.toscrape.com
    (and our local sample_page.html, which mimics the same structure).
    """
    soup = BeautifulSoup(html_content, "html.parser")
    results = []

    quote_blocks = soup.find_all("div", class_="quote")
    for block in quote_blocks:
        text_tag = block.find("span", class_="text")
        author_tag = block.find("span", class_="author")
        tag_links = block.find_all("a", class_="tag")

        text = text_tag.get_text(strip=True) if text_tag else "N/A"
        author = author_tag.get_text(strip=True) if author_tag else "N/A"
        tags = ", ".join(t.get_text(strip=True) for t in tag_links)

        results.append({"quote": text, "author": author, "tags": tags})

    return results


def save_to_csv(data, output_path):
    """Write the scraped list of dictionaries to a CSV file."""
    if not data:
        print("No data to save.")
        return

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["quote", "author", "tags"])
        writer.writeheader()
        writer.writerows(data)


def main():
    parser = argparse.ArgumentParser(
        description="Scrape quotes/author/tags from a webpage or local HTML file."
    )
    parser.add_argument(
        "--source",
        default="sample_page.html",
        help="URL to scrape (e.g. https://quotes.toscrape.com) OR path to a "
             "local HTML file. Defaults to the bundled sample_page.html demo."
    )
    parser.add_argument(
        "--output",
        default="output/scraped_data.csv",
        help="Path where the resulting CSV file will be saved."
    )
    args = parser.parse_args()

    print(f"Fetching content from: {args.source}")
    html = fetch_html(args.source)

    print("Parsing HTML with BeautifulSoup...")
    quotes = parse_quotes(html)

    print(f"Found {len(quotes)} quote(s).")
    for i, q in enumerate(quotes, start=1):
        print(f"{i}. \"{q['quote']}\" - {q['author']}  [{q['tags']}]")

    save_to_csv(quotes, args.output)
    print(f"\nSaved results to: {args.output}")


if __name__ == "__main__":
    main()
