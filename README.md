# Web Scraping Demo (Fake Jobs)

A minimal scraper that fetches the fake jobs page, parses job cards with Beautiful Soup, and prints the results. Includes simple retries, optional filtering, and a local-file fallback helper.

## Requirements
- Python 3.12+ (recommended)
- Virtual environment with:
  - `requests`
  - `beautifulsoup4`

Install inside your venv:
```bash
python -m pip install requests beautifulsoup4
```

## How It Works
- `fetch_html(retries=3, delay=2)`: fetches the live page with a custom User-Agent, uses retries, and raises on final failure.
- `load_local_html(path)`: loads HTML from a local file (e.g., `fake_jobs.html`) if you want to work offline.
- `parse_jobs(html)`: uses Beautiful Soup to extract title, company, location, and apply link from `.card-content` cards.
- `filter_jobs(...)`: optional text filters for company, location, or title substring.
- `main()`: fetches (or falls back), parses, filters, and prints the jobs.

## Running
From the project folder with your venv active:
```bash
python scraper.py
```

If you want to work offline, download once:
```bash
curl -o fake_jobs.html https://realpython.github.io/fake-jobs/
```
Then modify `main()` to use `load_local_html("fake_jobs.html")` when live fetch fails.

## Adjusting Filters
In `main()`, the call to `filter_jobs` can be adjusted or removed:
```python
jobs = filter_jobs(jobs, company=None, location=None, title_contains="Python")
```
Set parameters to `None` to disable a filter, or change the substring you want to match.

## Notes
- Network is required for live fetch; otherwise use the local file approach.
- The apply link is chosen as the last link in the card footer to pick the “Apply” URL.***
