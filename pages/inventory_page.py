from .base_page import BasePage

class InventoryPage(BasePage):
    def add_to_cart(self):
        self.page.click(".inventory_item:first-child button")
        self.page.click(".shopping_cart_link")