from pages.base_page import BasePage


class InventoryPage(BasePage):

    PRODUCT_NAMES = ".inventory_item_name"

    def get_product_names(self):
        self.page.locator(self.PRODUCT_NAMES).first.wait_for(
            state="visible"
        )
        return self.page.locator(self.PRODUCT_NAMES).all_inner_texts()

    def add_product_to_cart(self, product_name):

        product = self.page.locator(
            ".inventory_item"
        ).filter(has_text=product_name)

        product.locator("button").click()