from selenium.webdriver.common.by import By

class LoginPageLocators: 

    RESET_PASSWORD_BUTTON = By.XPATH, "//a[@href='/forgot-password']"

    EMAIL_LOGIN_FIELD = By.XPATH, "//input[@type='text']"
    PASSWORD_LOGIN_FIELD = By.XPATH, "//input[@type='password']"

    LOGIN_BUTTON = By.XPATH, "//button[text()='Войти']"