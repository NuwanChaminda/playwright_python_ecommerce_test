from .base_page import BasePage

class CheckoutPage(BasePage):
    def complete_checkout(self):
        self.page.fill("#first-name", "John")
        self.page.fill("#last-name", "Doe")
        self.page.fill("#postal-code", "12345")
        self.page.click("#continue")
        self.page.click("#finish")