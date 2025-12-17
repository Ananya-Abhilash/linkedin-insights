from datetime import datetime
from typing import Optional, List, Dict, Any

from app.core.cache import get_cache, set_cache
from app.core.database import get_database
from app.services.scraper_service import scrape_page_data, scrape_page_posts, scrape_page_employees
from app.services.ai_service import generate_page_summary


# -------------------------------
# Helper functions
# -------------------------------

def _serialize_mongo_doc(doc: Dict[str, Any]) -> Dict[str, Any]:
    """
    Convert MongoDB ObjectId to string for JSON serialization
    """
    if "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc


# -------------------------------
# Core Service Functions
# -------------------------------

def get_page_by_page_id(page_id: str, db):
    """
    Fetch a page by LinkedIn Page ID.
    Flow:
    Cache → DB → Scrape → Store → Cache → Return
    """

    cache_key = f"page:{page_id}"

    # 1. Cache check
    cached_page = get_cache(cache_key)
    if cached_page:
        return cached_page

    # 2. DB check
    page = db.pages.find_one({"linkedin_page_id": page_id})
    if page:
        page = _serialize_mongo_doc(page)
        set_cache(cache_key, page)
        return page

    # 3. Scrape if not found (Core Page Data)
    scraped_page = scrape_page_data(page_id)
    if not scraped_page:
        return None

    # 4. Scrape related entities (Posts & Employees)
    # Note: In a production system, these might be background tasks
    posts = scrape_page_posts(page_id)
    employees = scrape_page_employees(page_id)

    # 5. Generate AI Summary
    ai_summary = generate_page_summary(scraped_page)
    scraped_page["ai_summary"] = ai_summary

    # 6. Store in DB
    # Store Page
    scraped_page["created_at"] = datetime.utcnow()
    scraped_page["updated_at"] = datetime.utcnow()
    result = db.pages.insert_one(scraped_page)
    scraped_page["_id"] = str(result.inserted_id)

    # Store Posts
    if posts:
        for post in posts:
            post["posted_at"] = post["posted_at"] # Ensure datetime
        db.posts.insert_many(posts)

    # Store Employees
    if employees:
        db.employees.insert_many(employees)

    # 7. Cache result
    set_cache(cache_key, scraped_page)

    return scraped_page

def search_pages(
    db,
    name: Optional[str] = None,
    industry: Optional[str] = None,
    followers_min: Optional[int] = None,
    followers_max: Optional[int] = None,
    page: int = 1,
    limit: int = 10
) -> List[Dict[str, Any]]:
    """
    Search pages using filters with pagination
    """

    query: Dict[str, Any] = {}

    if name:
        query["name"] = {"$regex": name, "$options": "i"}

    if industry:
        query["industry"] = {"$regex": industry, "$options": "i"}

    if followers_min is not None or followers_max is not None:
        query["followers_count"] = {}
        if followers_min is not None:
            query["followers_count"]["$gte"] = followers_min
        if followers_max is not None:
            query["followers_count"]["$lte"] = followers_max

    skip = (page - 1) * limit

    cursor = (
        db.pages
        .find(query)
        .skip(skip)
        .limit(limit)
        .sort("followers_count", -1)
    )

    results = []
    for doc in cursor:
        results.append(_serialize_mongo_doc(doc))

    return results


def get_page_posts(
    page_id: str,
    db,
    limit: int = 15
) -> List[Dict[str, Any]]:
    """
    Get recent posts of a page
    """

    cache_key = f"page:{page_id}:posts:{limit}"

    cached_posts = get_cache(cache_key)
    if cached_posts:
        return cached_posts

    posts_cursor = (
        db.posts
        .find({"page_id": page_id})
        .sort("posted_at", -1)
        .limit(limit)
    )

    posts = []
    for post in posts_cursor:
        posts.append(_serialize_mongo_doc(post))

    set_cache(cache_key, posts)
    return posts


def get_page_employees(
    page_id: str,
    db,
    page: int = 1,
    limit: int = 10
) -> List[Dict[str, Any]]:
    """
    Get employees of a page with pagination
    """

    skip = (page - 1) * limit

    cursor = (
        db.employees
        .find({"page_id": page_id})
        .skip(skip)
        .limit(limit)
    )

    employees = []
    for emp in cursor:
        employees.append(_serialize_mongo_doc(emp))

    return employees
