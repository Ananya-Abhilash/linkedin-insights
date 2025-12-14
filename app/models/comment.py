from pydantic import BaseModel
from datetime import datetime

class Comment(BaseModel):
    post_id: str
    author_name: str
    content: str
    created_at: datetime
