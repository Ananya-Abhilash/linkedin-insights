from typing import List, Dict, Any

from app.core.cache import get_cache, set_cache
from app.utils.pagination import get_pagination_params


def _serialize_mongo_doc(doc: Dict[str, Any]) -> Dict[str, Any]:
    """
    Convert MongoDB ObjectId to string for JSON responses.
    """
    if "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc


# ---------------------------------
# Posts
# ---------------------------------

def get_posts_by_page_id(
    page_id: str,
    db,
    page: int = 1,
    limit: int = 10
) -> List[Dict[str, Any]]:

    cache_key = f"page:{page_id}:posts:{page}:{limit}"
    cached_posts = get_cache(cache_key)
    if cached_posts:
        return cached_posts

    skip, limit = get_pagination_params(page, limit)

    cursor = (
        db.posts
        .find({"page_id": page_id})
        .sort("posted_at", -1)
        .skip(skip)
        .limit(limit)
    )

    posts = [_serialize_mongo_doc(post) for post in cursor]

    set_cache(cache_key, posts)
    return posts


# ---------------------------------
# Comments
# ---------------------------------

def get_comments_by_post_id(
    post_id: str,
    db,
    page: int = 1,
    limit: int = 10
) -> List[Dict[str, Any]]:

    cache_key = f"post:{post_id}:comments:{page}:{limit}"
    cached_comments = get_cache(cache_key)
    if cached_comments:
        return cached_comments

    skip, limit = get_pagination_params(page, limit)

    cursor = (
        db.comments
        .find({"post_id": post_id})
        .sort("created_at", -1)
        .skip(skip)
        .limit(limit)
    )

    comments = [_serialize_mongo_doc(comment) for comment in cursor]

    set_cache(cache_key, comments)
    return comments
