from pages.base_page import BasePage
from locators.text_box_locators import TextBoxLocators

class TextBoxPage(BasePage):
    def navigate_to_text_box_page(self):
        self.click(TextBoxLocators.ELEMENTS_MENU)
        self.click(TextBoxLocators.TEXT_BOX_MENU)

    def submit_form(self, full_name, email, current_address, permanent_address):
        self.fill(TextBoxLocators.FULL_NAME_INPUT, full_name)
        self.fill(TextBoxLocators.EMAIL_INPUT, email)
        self.fill(TextBoxLocators.CURRENT_ADDRESS_INPUT, current_address)
        self.fill(TextBoxLocators.PERMANENT_ADDRESS_INPUT, permanent_address)
        self.click(TextBoxLocators.SUBMIT_BUTTON)
