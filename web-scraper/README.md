# Web Scraper for Quotes

A Python script that fetches pages from [quotes.toscrape.com](https://quotes.toscrape.com),
extracts each quote (text, author, tags) with BeautifulSoup, and saves them as
`quotes.json` and a readable `quotes.txt`.

## Source and why it is allowed

quotes.toscrape.com is a practice website built specifically for learning web
scraping. It has no login, no personal data, and it is meant to be scraped.
The script also stays polite: it sends a User-Agent, pauses 1 second between
page requests, and by default fetches only 20 quotes (2 pages).

## Setup and run

```
pip install -r requirements.txt
python scraper.py              # first 20 quotes
python scraper.py --limit 50   # collect more
```

## How it works

1. **HTTP handling**: `requests.get` with a timeout; `raise_for_status()` catches 404/500; failures are printed instead of crashing.
2. **HTML extraction**: each quote is a `div.quote` containing `span.text`, `small.author` and `div.tags a.tag`. Pagination uses the `li.next a` link.
3. **Formatting**: text is cleaned (whitespace and curly quote marks removed) and saved as JSON (`quotes.json`) and plain text (`quotes.txt`).

All CSS selectors are in one `SELECTORS` dictionary at the top of `scraper.py`,
so if the site changes only that block needs fixing. A quote block missing its
text or author is skipped (checked for `None` before calling `get_text`).

## Sample record

```json
{
  "text": "...",
  "author": "...",
  "tags": ["tag1", "tag2"]
}
```

## Problem I fixed (edit this to your own words)

Quote marks came out as garbled characters ("â") when a server did not declare
its character encoding, because `response.text` guessed the wrong encoding. I
switched to passing raw bytes (`response.content`) to BeautifulSoup, which
detects the encoding itself, and the quotes now come out clean.
