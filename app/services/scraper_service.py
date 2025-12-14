import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict

from app.utils.scraper_helpers import clean_text, get_meta_content


HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def scrape_page_data(page_id: str) -> Optional[Dict]:
    """
    Scrape publicly available LinkedIn Page data.
    Best-effort implementation (no auth, no bypass).
    """

    url = f"https://www.linkedin.com/company/{page_id}/"

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code != 200:
            return None

        soup = BeautifulSoup(response.text, "html.parser")

        # Page name (best-effort)
        name_tag = soup.find("h1")
        name = clean_text(name_tag.text) if name_tag else page_id

        # Meta description
        description = get_meta_content(soup, "description")

        return {
            "linkedin_page_id": page_id,
            "name": name,
            "url": url,
            "description": description,
            "industry": None,
            "website": None,
            "followers_count": 0,
            "head_count": None,
            "profile_image_url": None,
            "specialities": []
        }

    except Exception:
        return None
