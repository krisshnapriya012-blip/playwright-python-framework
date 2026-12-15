from pages.base_page import BasePage


class CartPage(BasePage):

    CART_ITEMS = ".cart_item"

    CHECKOUT_BUTTON = "#checkout"

    def get_cart_product_names(self):
        return self.page.locator(self.CART_ITEMS).locator(
            ".inventory_item_name"
        ).all_inner_texts()

    def open_cart(self):
        self.click(".shopping_cart_link")

    def remove_product(self, product_name):
        product = self.page.locator(
            ".cart_item"
        ).filter(has_text=product_name)
        product.locator("button").click()