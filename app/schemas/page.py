from pydantic import BaseModel
from typing import Optional, List

class PageResponse(BaseModel):
    page_id: str
    name: str
    industry: Optional[str]
    followers_count: int
    description: Optional[str]
    website: Optional[str]
    profile_image_url: Optional[str]
