from selenium.webdriver.common.by import By

class AccountPageLocators: 

    ORDER_HISTORY_BUTTON = By.XPATH, "//a[@href='/account/order-history']"
    LOGOUT_BUTTON = By.XPATH, "//button[text()='Выход']"
