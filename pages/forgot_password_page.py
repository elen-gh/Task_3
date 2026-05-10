from allure import step
from pages.base_page import BasePage 
from locators.forgot_password_page_locators import ForgotPasswordPageLocators

class ForgotPasswordPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def fill_email_for_reset_password(self, email):
        with step(f"Enter email: {email}"): 
            self.enter_text(ForgotPasswordPageLocators.EMAIL_RESET_FIELD, email)
            
    @step("Click CONFIRMATION_RESET_BUTTON")
    def confirmation_reset_button_click(self):
        self.click_element(ForgotPasswordPageLocators.CONFIRMATION_RESET_BUTTON)

    def wait_for_new_window_and_check_url(self, expected_url_part):
        self.switch_to_last_window()
        self.wait_for_url_contains(expected_url_part)
        return self.get_current_url()

