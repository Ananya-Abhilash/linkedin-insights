from pydantic import BaseModel
from typing import Optional


class EmployeeResponse(BaseModel):
    name: str
    designation: Optional[str]
    profile_url: Optional[str]
