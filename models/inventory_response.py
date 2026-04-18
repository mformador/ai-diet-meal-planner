from pydantic import BaseModel
from typing import List


class InventoryResponse(BaseModel):
    usable_items: List[str]
    message: str