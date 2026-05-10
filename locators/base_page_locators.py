from selenium.webdriver.common.by import By

class BasePageLocators:
    ACCOUNT_BUTTON = By.XPATH, "//a[@href='/account']"
    FEED_BUTTON = By.XPATH, "//a[@href='/feed']"
    BUILDER_BUTTON = By.XPATH, "//a[@href='/']"