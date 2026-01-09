import requests
from bs4 import BeautifulSoup
import logging
import time

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

URL = "https://realpython.github.io/fake-jobs/"
HEADERS={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}


def fetch_html(retries=3, delay=2):
    """Fetch page HTML from the live site."""
    for attempt in range(retries):
        try:
            resp = requests.get(URL, timeout=10, headers=HEADERS)
            resp.raise_for_status()
            return resp.text
        except Exception as exc:
            # is_last variable to check if it's the last attempt, to avoid unnecessary logging
            is_last = attempt == retries - 1
            logging.warning("Fetch attempt %d/%d failed: %s", attempt + 1, retries, exc)
            # If it's the last attempt, re-raise the exception
            if is_last:
                logging.error("Failed to fetch HTML after %d attempts.", retries)
                raise
            logging.info("Retrying in %d seconds...", delay)
            time.sleep(delay)


def parse_jobs(html):
    """Parse job cards and return a list of dicts."""
    soup = BeautifulSoup(html, "html.parser")
    jobs = []
    for card in soup.select(".card-content"):
        title = card.select_one("h2.title").get_text(strip=True)
        company = card.select_one("h3.subtitle").get_text(strip=True)
        location = card.select_one("p.location").get_text(strip=True)
        footer = card.select_one(".card-footer")
        apply_link = footer.select("a")[-1]["href"] if footer else None
        jobs.append(
            {
                "title": title,
                "company": company,
                "location": location,
                "apply_link": apply_link,
            }
        )
    return jobs

def load_local_html(filepath="fake_jobs.html"):
    """Load HTML content from a local file."""
    with open(filepath, "r", encoding="utf-8") as file:
        return file.read()

# Optional: Function to filter jobs based on criteria
def filter_jobs(jobs, company = None, location = None, title_contains = None):
    filtered = []
    for job in jobs:
        if company and company.lower() not in job["company"].lower():
            continue
        if location and location.lower() not in job["location"].lower():
            continue
        if title_contains and title_contains.lower() not in job["title"].lower():
            continue
        filtered.append(job)
    return filtered

def main():
    try:
        html = fetch_html()
    except Exception as e:
        print(f"Live fetch failed: {e}. Using local file instead.")
        html = load_local_html()
    jobs = parse_jobs(html)
    # Optional: Apply filters to jobs 
    jobs = filter_jobs(jobs, company=None, location=None, title_contains="Python")  # Adjust filters as needed
    print(f"Found {len(jobs)} jobs:")
    for job in jobs:
        print(f"{job['title']} — {job['company']} — {job['location']} — {job['apply_link']}")


if __name__ == "__main__":
    main()
