from typing import List
from pydantic import BaseModel

from .recipe_step import RecipeStep


class RecipeResponse(BaseModel):
    title: str
    ingredients: List[str]
    steps: List[RecipeStep]