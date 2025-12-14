from pydantic import BaseModel
from datetime import datetime

class Post(BaseModel):
    page_id: str
    content: str
    likes_count: int
    comments_count: int
    shares_count: int
    posted_at: datetime

