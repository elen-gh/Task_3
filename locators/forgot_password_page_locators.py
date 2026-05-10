from selenium.webdriver.common.by import By

class ForgotPasswordPageLocators:

    EMAIL_RESET_FIELD = By.XPATH, "//label[text()='Email']/following-sibling::input"
    CONFIRMATION_RESET_BUTTON = By.XPATH, "//button[text()='Восстановить']"
