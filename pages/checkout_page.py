from pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME = "#first-name"
    LAST_NAME = "#last-name"
    POSTAL_CODE = "#postal-code"

    CONTINUE_BUTTON = "#continue"
    FINISH_BUTTON = "#finish"

    def enter_customer_information(self, first_name, last_name, postal_code):
        
        self.enter_text(self.FIRST_NAME, first_name)

        self.enter_text(self.LAST_NAME, last_name)

        self.enter_text(self.POSTAL_CODE, postal_code)

    def continue_checkout(self):

        self.click(self.CONTINUE_BUTTON)

    def finish_checkout(self):

        self.click(self.FINISH_BUTTON)

    def get_confirmation_message(self):

        return self.get_text(".complete-header")

