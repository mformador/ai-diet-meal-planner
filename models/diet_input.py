from pydantic import BaseModel
from typing import List


class DietInput(BaseModel):
    items: List[str]
    diet: str