# Documentation - Web Scraper (BeautifulSoup)

## 1. Objective

Demonstrate how to extract structured data from an HTML page using
Python, turning unstructured web content into a clean, analysis-ready
CSV dataset.

## 2. How It Works (Logic Flow)

1. `fetch_html()` checks whether the given `--source` is a URL or a
   local file path. If it's a URL, it sends an HTTP GET request using
   `requests`; if it's a local path, it simply opens and reads the
   file. This dual-mode design means the same parsing logic works
   identically whether the data comes from the live internet or from
   disk.
2. `parse_quotes()` passes the raw HTML into `BeautifulSoup`, which
   builds a navigable parse tree. The function then searches for all
   `<div class="quote">` blocks, and within each one extracts the
   quote text, author name, and tag links using BeautifulSoup's
   `find()` / `find_all()` methods with class-name selectors.
3. Each extracted record is stored as a dictionary, and the full list
   of dictionaries is written to a CSV file using Python's built-in
   `csv.DictWriter`.

## 3. Key Design Decisions

- **Dual source support (URL or file)** was the most important design
  choice: it lets the exact same scraping logic be fully tested and
  demonstrated offline (via `sample_page.html`) while still being
  ready to point at a real, live website.
- **A custom `User-Agent` header** is sent with live requests, since
  many websites block requests that don't look like they're coming
  from a real browser.
- **`response.raise_for_status()`** ensures that failed requests
  (404, 500, etc.) raise a clear error instead of silently returning
  broken/empty HTML.

## 4. Possible Future Improvements

- Add pagination support to scrape multiple pages automatically
- Add command-line filtering (e.g. scrape only quotes with a specific tag)
- Store results in a database (SQLite) instead of/in addition to CSV
- Add retry logic with exponential backoff for unreliable connections

## 5. Testing Performed

The scraper was tested against the bundled `sample_page.html`, which
mirrors the structure of a real quotes website. All 5 sample quotes,
their authors, and their tags were correctly extracted and written to
`output/scraped_data.csv` with no missing or malformed fields. The
same code path (`parse_quotes()`) would run identically against a
live URL such as `https://quotes.toscrape.com`, since the HTML
structure is the same.

## 6. Ethical Note on Web Scraping

When scraping real websites, always check the site's `robots.txt` and
Terms of Service, avoid sending excessive requests in a short time
(add delays between requests), and only collect publicly available
data for personal/educational use.
