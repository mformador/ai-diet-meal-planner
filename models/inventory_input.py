from pydantic import BaseModel
from typing import List


class InventoryInput(BaseModel):
    items: List[str]