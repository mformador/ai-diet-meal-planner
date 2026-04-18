from agents.inventory_agent import InventoryAgent
from agents.diet_agent import DietAgent
from models import InventoryInput, DietInput


class ManagerAgent:
    def __init__(self):
        self.inventory_agent = InventoryAgent()
        self.diet_agent = DietAgent()

    def run(self, items, diet):
        inventory_input = InventoryInput(items=items)
        inventory_response = self.inventory_agent.run(inventory_input)

        usable_items = inventory_response.usable_items

        diet_input = DietInput(
            items=usable_items,
            diet=diet
        )
        diet_response = self.diet_agent.run(diet_input)

        return {
            "usable_items": usable_items,
            "diet_filtered": diet_response.compatible_items,
            "suggestions": diet_response.suggested_recipe_ideas
        }