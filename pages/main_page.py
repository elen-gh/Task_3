from allure import step
from selenium.webdriver import ActionChains
from pages.base_page import BasePage
from locators.base_page_locators import BasePageLocators
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @step("Click ACCOUNT_BUTTON")
    def account_button_click(self):
        self.click_element(BasePageLocators.ACCOUNT_BUTTON)

    @step("Click FEED_BUTTON")
    def feed_button_click(self):
        self.click_element(BasePageLocators.FEED_BUTTON)

    @step("Click BUILDER_BUTTON")
    def builder_button_click(self):
        self.click_element(BasePageLocators.BUILDER_BUTTON)

    @step("Visibility BUILDER_TITLE")
    def builder_title_visibility(self):
        return self.wait_for_element_visible(MainPageLocators.BUILDER_TITLE)
    
    @step("Click INGREDIENT_CARD")
    def ingredient_card_click(self):
        self.click_element(MainPageLocators.INGREDIENT_CARD)

    @step("Visibility INGREDIENT_DETAIL")
    def ingredient_detail_visibility(self):
        return self.wait_for_element_visible(MainPageLocators.INGREDIENT_DETAIL_POPUP)
    
    @step("Click POPUP_CLOSE_BUTTON")
    def popup_close_button_click(self):
        self.click_element(MainPageLocators.POPUP_CLOSE_BUTTON)

    @step("Invisibility INGREDIENT_DETAIL")
    def ingredient_detail_invisibility(self):
        return self.wait_for_invisibility(MainPageLocators.INGREDIENT_DETAIL_POPUP)
    
    @step("Drag INGREDIENT_TO_ORDER")
    def drag_ingredient_to_order(self):
        source = self.find_element(MainPageLocators.INGREDIENT_CARD)
        target = self.find_element(MainPageLocators.CONSTRUCTOR_CARD)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(source, target).perform()

    @step("Get INGREDIENT_COUNTER")
    def get_ingredient_count(self):
        return self.find_element(MainPageLocators.COUNTER_INGREDIENT_ICON).text

    @step("Click ORDER_CONFIRMATION_BUTTON")
    def order_confirmation_button_click(self):
        self.click_element(MainPageLocators.ORDER_CONFIRMATION_BUTTON)

    @step("Visibility ORDER_CONFIRMATION_POPUP")
    def order_confirmation_visibility(self):
        return self.wait_for_element_visible(MainPageLocators.ORDER_CONFIRMATION_POPUP)
    
    @step("Get ORDER_NUMBER_POPUP")
    def get_order_number_popup(self):
        return self.wait_for_element_visible(MainPageLocators.ORDER_NUMBER).text
    


    