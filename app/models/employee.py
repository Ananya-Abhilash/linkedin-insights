from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class Employee(BaseModel):
    page_id: str
    name: str
    designation: Optional[str]
    profile_url: Optional[str]
    created_at: datetime
