from selenium.webdriver.common.by import By

class FeedPageLocators:

    ORDER_CARD = By.XPATH, "//img[contains(@class, 'OrderHistory') and @alt]"
    ORDER_DETAIL_POPUP = By.XPATH, "//*[text()='Cостав']"

    @staticmethod
    def GET_ORDER_NUMBER(order_id):
        return (By.XPATH, f"//*[text()='#0{order_id}']")

    TOTAL_COMPLETED_COUNTER = By.XPATH, "(//*[contains(@class, 'text_type_digits-large')])[1]"
    TODAY_COMPLETED_COUNTER = By.XPATH, "(//*[contains(@class, 'text_type_digits-large')])[2]"

    @staticmethod
    def GET_ORDER_IN_PROCESS(order_id):
        return (By.XPATH, f"//ul[contains(@class, 'OrderFeed_orderListReady')]//li[contains(., '{order_id}')]")
