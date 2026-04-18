from typing import List

from fastapi import FastAPI
from pydantic import BaseModel

from app.logging import get_logger
from agents import DietAgent, InventoryAgent, ManagerAgent, PlannerAgent
from config import run_server
from models import (
    DietInput,
    DietResponse,
    InventoryInput,
    InventoryResponse,
    RecipeResponse
)


app = FastAPI(title="AI Diet & Meal Planner")
logger = get_logger("app")


class AskInput(BaseModel):
    items: List[str]
    diet: str


class PlanInput(BaseModel):
    base_recipe: str


class RecommendResponse(BaseModel):
    recipes: List[RecipeResponse]


@app.get("/")
async def root():
    return {"message": "Success!"}


@app.post("/inventory", response_model=InventoryResponse)
async def inventory_endpoint(items: InventoryInput):
    return InventoryAgent().run(items)


@app.post("/inventory/", response_model=InventoryResponse, include_in_schema=False)
async def inventory_endpoint_slash(items: InventoryInput):
    return InventoryAgent().run(items)


@app.post("/diet", response_model=DietResponse)
async def diet_endpoint(diet_input: DietInput):
    return DietAgent().run(diet_input)


@app.post("/diet/", response_model=DietResponse, include_in_schema=False)
async def diet_endpoint_slash(diet_input: DietInput):
    return DietAgent().run(diet_input)


@app.post("/ask")
async def ask_endpoint(ask_input: AskInput):
    logger.info(
        "Received /ask request: items=%s, diet=%s",
        ask_input.items,
        ask_input.diet
    )

    result = ManagerAgent().run(
        items=ask_input.items,
        diet=ask_input.diet
    )

    logger.info(
        "/ask response: suggestions=%s",
        result.get("suggestions", [])
    )

    return result


@app.post("/ask/", include_in_schema=False)
async def ask_endpoint_slash(ask_input: AskInput):
    return await ask_endpoint(ask_input)


@app.post("/plan", response_model=RecipeResponse)
async def plan_endpoint(plan_input: PlanInput):
    logger.info(
        "Received /plan request: base_recipe=%s",
        plan_input.base_recipe
    )

    recipe = PlannerAgent().run(plan_input.base_recipe)

    logger.info(
        "/plan response: title=%s",
        recipe.title
    )

    return recipe


@app.post("/plan/", response_model=RecipeResponse, include_in_schema=False)
async def plan_endpoint_slash(plan_input: PlanInput):
    return await plan_endpoint(plan_input)


@app.post("/recommend", response_model=RecommendResponse)
async def recommend_endpoint(ask_input: AskInput):
    recipe_count = 2

    logger.info(
        "Received /recommend request: items=%s, diet=%s, recipe_count=%s",
        ask_input.items,
        ask_input.diet,
        recipe_count
    )

    manager_result = ManagerAgent().run(
        items=ask_input.items,
        diet=ask_input.diet
    )

    suggestions = manager_result.get("suggestions", [])[:recipe_count]

    recipes = [
        PlannerAgent().run(suggestion)
        for suggestion in suggestions
    ]

    logger.info(
        "/recommend response: recipes_returned=%s",
        len(recipes)
    )

    return {
        "recipes": recipes
    }


@app.post("/recommend/", response_model=RecommendResponse, include_in_schema=False)
async def recommend_endpoint_slash(ask_input: AskInput):
    return await recommend_endpoint(ask_input)


if __name__ == "__main__":
    run_server()