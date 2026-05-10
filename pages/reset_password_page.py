from allure import step
from pages.base_page import BasePage 
from locators.reset_password_page_locators import ResetPasswordPageLocators


class ResetPasswordPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
            
    @step("Click PASSWORD_VISIBILITY_TOGGLE")
    def password_visibility_toggle_click(self):
        self.click_nativ_element(ResetPasswordPageLocators.PASSWORD_VISIBILITY_TOGGLE)

    @step("Find PASSWORD_RESET_FIELD")
    def reset_password_field_find(self):
        return self.find_element(ResetPasswordPageLocators.PASSWORD_RESET_CONTAINER)
