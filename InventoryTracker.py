class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, item_name, quantity):
        self.inventory[item_name] = quantity

    # New method 1
    def checkStockLevel(self, item_name):
        return self.inventory.get(item_name, 0)

    # New method 2
    def alertLowStock(self, item_name, threshold=5):
        if self.inventory.get(item_name, 0) <= threshold:
            return f"Alert: {item_name} stock is low!"
        return f"{item_name} stock is sufficient."