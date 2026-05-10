from allure import step
from pages.base_page import BasePage 
from locators.login_page_locators import LoginPageLocators

class LoginPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @step("Click RESET_PASSWORD_BUTTON")
    def reset_password_button_click(self):
        self.click_element(LoginPageLocators.RESET_PASSWORD_BUTTON)
    
    def fill_data_for_login(self, email, password):
        with step(f"Enter email: {email}"): 
            self.enter_text(LoginPageLocators.EMAIL_LOGIN_FIELD, email)
        with step(f"Enter password: {password}"): 
            self.enter_text(LoginPageLocators.PASSWORD_LOGIN_FIELD, password)

    @step("Click LOGIN_BUTTON")
    def login_button_click(self):
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    def login(self, email, password):
        with step(f"Login"):
            self.enter_text(LoginPageLocators.EMAIL_LOGIN_FIELD, email)
            self.enter_text(LoginPageLocators.PASSWORD_LOGIN_FIELD, password)
            self.click_element(LoginPageLocators.LOGIN_BUTTON)
    