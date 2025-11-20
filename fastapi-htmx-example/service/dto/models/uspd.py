from typing import Optional
from pydantic import BaseModel


class Uspd(BaseModel):
    id: Optional[int] = None
    address: Optional[str] = None
    access_level: Optional[str] = None
    password: Optional[str] = None
