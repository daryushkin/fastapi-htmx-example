from typing import Optional
from pydantic import BaseModel


class Uspd(BaseModel):
    id: int
    address: Optional[str] = None
    access_level: Optional[str] = None
    password: Optional[str] = None
