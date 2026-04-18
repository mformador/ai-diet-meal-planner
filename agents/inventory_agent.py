from models import InventoryInput, InventoryResponse


class InventoryAgent:
    def run(self, user_input: InventoryInput) -> InventoryResponse:
        usable_items = self.clean_items(user_input.items)

        return InventoryResponse(
            usable_items=usable_items,
            message="Inventory cleaned successfully."
        )

    @staticmethod
    def clean_items(items):
        invalid_values = {"", " ", "none", "null", "n/a", "na", "???", "?", "-", "--"}
        cleaned = []

        for item in items:
            value = str(item).strip()

            if not value:
                continue

            if value.lower() in invalid_values:
                continue

            cleaned.append(value)

        return cleaned