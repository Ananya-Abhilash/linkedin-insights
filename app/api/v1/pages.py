from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional, List

from app.core.database import get_database
from app.services.page_service import (
    get_page_by_page_id,
    search_pages,
    get_page_posts,
    get_page_employees
)

router = APIRouter()

@router.get("/{page_id}")
def fetch_page(
    page_id: str,
    db=Depends(get_database)
):
    page = get_page_by_page_id(page_id, db)
    if not page:
        raise HTTPException(
            status_code=404,
            detail="LinkedIn Page not found"
        )
    return page

@router.get("/")
def filter_pages(
    name: Optional[str] = Query(None, description="Search by page name"),
    industry: Optional[str] = Query(None, description="Search by industry"),
    followers_min: Optional[int] = Query(None, ge=0),
    followers_max: Optional[int] = Query(None, ge=0),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db=Depends(get_database)
):

    pages = search_pages(
        db=db,
        name=name,
        industry=industry,
        followers_min=followers_min,
        followers_max=followers_max,
        page=page,
        limit=limit
    )

    return {
        "page": page,
        "limit": limit,
        "count": len(pages),
        "data": pages
    }

@router.get("/{page_id}/posts")
def fetch_page_posts(
    page_id: str,
    limit: int = Query(15, ge=1, le=50),
    db=Depends(get_database)
):
    posts = get_page_posts(
        page_id=page_id,
        db=db,
        limit=limit
    )

    return {
        "page_id": page_id,
        "count": len(posts),
        "posts": posts
    }

@router.get("/{page_id}/employees")
def fetch_page_employees(
    page_id: str,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=50),
    db=Depends(get_database)
):

    employees = get_page_employees(
        page_id=page_id,
        db=db,
        page=page,
        limit=limit
    )

    return {
        "page_id": page_id,
        "page": page,
        "limit": limit,
        "count": len(employees),
        "employees": employees
    }
