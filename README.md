# Web Scraper (BeautifulSoup)

**Intern ID:** CITS4010
**Intern Name:** Raziq Saifi
**Internship Duration:** 4 Weeks
**Project Name:** Web Scraper (BeautifulSoup)
**Domain:** Python Programming

## Project Scope

This project demonstrates web scraping fundamentals using Python's
`requests` and `BeautifulSoup` libraries. The scraper extracts
structured data — quotes, their authors, and associated tags — from
an HTML page, and saves the results into a clean CSV file ready for
further analysis. It is designed to work both against a **live
website** (e.g. quotes.toscrape.com) and against a **local HTML
file**, which makes it easy to test and demo without depending on a
live internet connection.

## Features

- Fetches HTML from any URL or local file via a single `--source` flag
- Parses content using `BeautifulSoup`'s class-based selectors
- Extracts quote text, author name, and tags for each entry
- Exports all scraped data to a structured CSV file
- Graceful error handling for failed network requests
- Includes a bundled `sample_page.html` so the scraper can be fully
  tested offline

## Tech Stack

- Python 3
- `requests` - for HTTP requests to live websites
- `beautifulsoup4` - for parsing and extracting HTML content
- Built-in `csv` module - for exporting results

## Folder Structure

```
02_Web_Scraper_BeautifulSoup/
├── web_scraper.py             # main script
├── sample_page.html           # offline test page (mimics quotes.toscrape.com)
├── README.md                  # this file
├── documentation.md           # detailed documentation
├── output/
│   └── scraped_data.csv       # sample scraped output
└── screenshots/
    └── scraper_output.png     # sample run output
```

## How to Run

```bash
# Scrape a live website
python3 web_scraper.py --source "https://quotes.toscrape.com" --output output/scraped_data.csv

# Scrape the bundled offline sample page (no internet required)
python3 web_scraper.py --source sample_page.html --output output/scraped_data.csv
```

## Sample Output

See `screenshots/scraper_output.png` for terminal output and
`output/scraped_data.csv` for the resulting data file.

## Deliverables Included

- [x] Source Code (`web_scraper.py`)
- [x] README File
- [x] Screenshots / Output Images
- [x] Output Dataset (`output/scraped_data.csv`)
- [x] Documentation (`documentation.md`)

## Author

**Raziq Saifi** | Intern ID: CITS4010 | Python Programming Internship
