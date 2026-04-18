from pydantic import BaseModel


class RecipeStep(BaseModel):
    step_number: int
    instruction: str