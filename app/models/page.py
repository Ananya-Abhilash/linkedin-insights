from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class Page(BaseModel):
    linkedin_page_id: str
    name: str
    url: str
    description: Optional[str]
    industry: Optional[str]
    website: Optional[str]
    followers_count: int
    head_count: Optional[int]
    profile_image_url: Optional[str]
    specialities: List[str] = []
    created_at: datetime
    updated_at: datetime
