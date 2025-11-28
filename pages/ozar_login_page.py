from pages.base_page import BasePage
from locators.ozar_login_locators import OzarLoginLocators

class OzarLoginPage(BasePage):
    def navigate_to_login_page(self):
        self.navigate("https://app.ozar.ai/login")

    def login(self, email, password):
        self.fill(OzarLoginLocators.EMAIL_INPUT, email)
        self.fill(OzarLoginLocators.PASSWORD_INPUT, password)
        self.click(OzarLoginLocators.SUBMIT_BUTTON)
