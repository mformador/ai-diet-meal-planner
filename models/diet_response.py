from pydantic import BaseModel
from typing import List


class DietResponse(BaseModel):
    compatible_items: List[str]
    suggested_recipe_ideas: List[str]