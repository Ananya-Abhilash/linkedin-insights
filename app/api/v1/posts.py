from fastapi import APIRouter, Depends, Query, HTTPException
from typing import Optional

from app.core.database import get_database
from app.services.post_service import (
    get_posts_by_page_id,
    get_comments_by_post_id
)

router = APIRouter()


# ---------------------------------
# Get Posts of a Page
# ---------------------------------
@router.get("/page/{page_id}")
def fetch_posts_by_page(
    page_id: str,
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(10, ge=1, le=50, description="Posts per page"),
    db=Depends(get_database)
):
    """
    Get posts of a LinkedIn Page with pagination.
    """
    posts = get_posts_by_page_id(
        page_id=page_id,
        db=db,
        page=page,
        limit=limit
    )

    return {
        "page_id": page_id,
        "page": page,
        "limit": limit,
        "count": len(posts),
        "posts": posts
    }


# ---------------------------------
# Get Comments of a Post
# ---------------------------------
@router.get("/{post_id}/comments")
def fetch_post_comments(
    post_id: str,
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(10, ge=1, le=50, description="Comments per page"),
    db=Depends(get_database)
):
    """
    Get comments of a post with pagination.
    """
    comments = get_comments_by_post_id(
        post_id=post_id,
        db=db,
        page=page,
        limit=limit
    )

    return {
        "post_id": post_id,
        "page": page,
        "limit": limit,
        "count": len(comments),
        "comments": comments
    }
