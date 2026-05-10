from pages.base_page import BasePage 
from allure import step
from locators.account_page_locators import AccountPageLocators
from locators.feed_page_locators import FeedPageLocators

class AccountPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
   
    @step("Click ORDER_HISTORY_BUTTON")
    def order_history_button_click(self):
        self.click_element(AccountPageLocators.ORDER_HISTORY_BUTTON)

    @step("Click LOGOUT_BUTTON")
    def logout_button_click(self):
        self.click_element(AccountPageLocators.LOGOUT_BUTTON)

    @step("Displayed ORDER_NUMBER")
    def is_order_number_displayed(self, order_id):
        dynamic_locator = FeedPageLocators.GET_ORDER_NUMBER(order_id)
        element = self.wait_for_element_visible(dynamic_locator, timeout=15)
        return element.is_displayed()

       