from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators
from allure import step

class FeedPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @step("Click ORDER_CARD")
    def order_card_click(self):
        self.click_element(FeedPageLocators.ORDER_CARD)

    @step("Visibility ORDER_DETAIL")
    def order_detail_visibility(self):
        return self.wait_for_element_visible(FeedPageLocators.ORDER_DETAIL_POPUP)
    
    @step("Displayed ORDER_NUMBER")
    def is_order_number_displayed(self, order_id):
        dynamic_locator = FeedPageLocators.GET_ORDER_NUMBER(order_id)
        element = self.wait_for_element_visible(dynamic_locator, timeout=15)
        return element.is_displayed()
    
    @step("Get TOTAL_COMPLETED_COUNTER")
    def get_total_completed_counter(self):
        return self.get_counter_dynamic(FeedPageLocators.TOTAL_COMPLETED_COUNTER)
    
    @step("Get TODAY_COMPLETED_COUNTER")
    def get_today_completed_counter(self):
        return self.get_counter_dynamic(FeedPageLocators.TODAY_COMPLETED_COUNTER)
        
    @step("Displayed ORDER_IN_PROCESS")
    def is_order_in_process_displayed(self, order_id):
        dynamic_locator = FeedPageLocators.GET_ORDER_IN_PROCESS(order_id)
        element = self.wait_for_element_visible(dynamic_locator, timeout=15)
        return element.is_displayed()