from pydantic import BaseModel, Field
from typing import Optional

class BrewBase(BaseModel):
    method: str = Field(..., min_length=2)
    ratio: str
    grind: str
    rating: int = Field(..., ge=1, le=5)
    notes: str

class BrewCreate(BrewBase):
    pass

class Brew(BrewBase):
    id: int