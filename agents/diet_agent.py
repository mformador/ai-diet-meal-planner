from models import DietInput, DietResponse


class DietAgent:
    def run(self, diet_input: DietInput) -> DietResponse:
        compatible_items = self.filter_by_diet(
            diet_input.items,
            diet_input.diet
        )

        suggested_recipe_ideas = self.default_recipe_ideas(diet_input.diet)

        return DietResponse(
            compatible_items=compatible_items,
            suggested_recipe_ideas=suggested_recipe_ideas
        )

    @staticmethod
    def filter_by_diet(items, diet):
        diet = diet.lower().strip()

        incompatible_keywords = {
            "vegan": [
                "chicken", "beef", "pork", "fish", "tuna", "salmon",
                "egg", "milk", "cheese", "yogurt", "butter", "honey"
            ],
            "keto": [
                "rice", "pasta", "bread", "potato", "sugar", "flour",
                "oats", "cereal", "banana"
            ],
            "gluten-free": [
                "wheat", "flour", "bread", "pasta", "barley", "rye",
                "couscous"
            ],
            "paleo": [
                "milk", "cheese", "yogurt", "butter", "rice", "pasta",
                "bread", "beans", "lentils", "peanuts", "soy", "tofu",
                "sugar"
            ],
            "mediterranean": []
        }

        blocked = incompatible_keywords.get(diet, [])
        compatible = []

        for item in items:
            value = str(item).strip()

            if not value:
                continue

            if any(keyword in value.lower() for keyword in blocked):
                continue

            compatible.append(value)

        return compatible

    @staticmethod
    def default_recipe_ideas(diet):
        diet_name = diet.strip().title()

        return [
            f"{diet_name} vegetable bowl",
            f"{diet_name} salad",
            f"{diet_name} soup",
            f"{diet_name} stir-fry",
            f"{diet_name} roasted plate"
        ]