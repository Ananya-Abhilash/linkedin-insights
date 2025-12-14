from pydantic import BaseModel
from datetime import datetime

class PostResponse(BaseModel):
    content: str
    likes_count: int
    comments_count: int
    posted_at: datetime
