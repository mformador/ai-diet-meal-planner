from models import RecipeResponse, RecipeStep


class PlannerAgent:
    def run(self, base_recipe: str) -> RecipeResponse:
        title = self.clean_title(base_recipe)

        ingredients = [
            "Main compatible ingredients",
            "Olive oil or preferred cooking oil",
            "Fresh herbs or spices",
            "Salt",
            "Black pepper"
        ]

        steps = [
            RecipeStep(step_number=1, instruction=f"Prepare all ingredients for {title}."),
            RecipeStep(step_number=2, instruction="Wash, peel, and chop the ingredients as needed."),
            RecipeStep(step_number=3, instruction="Heat a pan with olive oil or the preferred cooking oil."),
            RecipeStep(step_number=4, instruction="Cook the ingredients until tender and well combined."),
            RecipeStep(step_number=5, instruction="Season to taste and serve warm.")
        ]

        return RecipeResponse(
            title=title,
            ingredients=ingredients,
            steps=steps
        )

    @staticmethod
    def clean_title(base_recipe: str) -> str:
        title = str(base_recipe).strip()

        if not title:
            return "Simple Healthy Recipe"

        return title.title()