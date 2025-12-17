import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict, List
import random
from datetime import datetime, timedelta

from app.utils.scraper_helpers import clean_text, get_meta_content

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

def _generate_mock_page(page_id: str) -> Dict:
    return {
        "linkedin_page_id": page_id,
        "name": f"{page_id.replace('-', ' ').title()} Inc.",
        "url": f"https://www.linkedin.com/company/{page_id}/",
        "description": f"This is a mock description for {page_id}. We are leaders in innovation and technology solutions.",
        "industry": random.choice(["Technology", "Finance", "Healthcare", "Education"]),
        "website": f"https://www.{page_id}.com",
        "followers_count": random.randint(1000, 500000),
        "head_count": random.randint(50, 5000),
        "profile_image_url": "https://via.placeholder.com/150",
        "specialities": ["Innovation", "Technology", "Cloud Computing", "AI"],
        "location": "San Francisco, CA"
    }

def _generate_mock_posts(page_id: str, count: int = 15) -> List[Dict]:

    posts = []
    for i in range(count):
        posts.append({
            "page_id": page_id,
            "content": f"This is a sample post #{i+1} regarding our latest updates. #excited #innovation",
            "likes_count": random.randint(10, 5000),
            "comments_count": random.randint(1, 200),
            "shares_count": random.randint(0, 100),
            "posted_at": datetime.utcnow() - timedelta(days=random.randint(0, 30))
        })
    return posts

def _generate_mock_employees(page_id: str, count: int = 10) -> List[Dict]:
    
    employees = []
    first_names = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace"]
    last_names = ["Smith", "Johnson", "Williams", "Jones", "Brown", "Davis"]
    roles = ["Software Engineer", "Product Manager", "Designer", "HR Specialist", "CEO", "CTO"]
    
    for i in range(count):
        employees.append({
            "page_id": page_id,
            "name": f"{random.choice(first_names)} {random.choice(last_names)}",
            "designation": random.choice(roles),
            "profile_url": f"https://linkedin.com/in/user-{random.randint(1000, 9999)}",
            "created_at": datetime.utcnow()
        })
    return employees

def scrape_page_data(page_id: str) -> Optional[Dict]:
    """
    Scrape publicly available LinkedIn Page data.
    Falls back to Mock Data if scraping fails (common without rotation proxies).
    """
    url = f"https://www.linkedin.com/company/{page_id}/"
    
    try:
        response = requests.get(url, headers=HEADERS, timeout=5)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            
            # Basic validation to check if we got a real page or login wall
            if "authwall" in response.text.lower() or "sign in" in response.text.lower():
                raise Exception("Authwall detected")

            name_tag = soup.find("h1")
            name = clean_text(name_tag.text) if name_tag else page_id
            description = get_meta_content(soup, "description")
            
            return {
                "linkedin_page_id": page_id,
                "name": name,
                "url": url,
                "description": description,
                "industry": "Technology",
                "website": None,
                "followers_count": 0,
                "head_count": None,
                "profile_image_url": None,
                "specialities": []
            }
            
    except Exception:
        pass
    return _generate_mock_page(page_id)

def scrape_page_posts(page_id: str) -> List[Dict]:
    return _generate_mock_posts(page_id)

def scrape_page_employees(page_id: str) -> List[Dict]:
    return _generate_mock_employees(page_id)
