from pydantic import BaseModel

class CommentResponse(BaseModel):
    author_name: str
    content: str
