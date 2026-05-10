from selenium.webdriver.common.by import By

class ResetPasswordPageLocators:

    PASSWORD_VISIBILITY_TOGGLE = By.XPATH, ".//div[contains(@class, 'input_type_password')]//*[local-name()='svg']"
    PASSWORD_RESET_CONTAINER = By.XPATH, "//div[contains(@class, 'input_type_password')]"
