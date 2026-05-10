from selenium.webdriver.common.by import By

class MainPageLocators:

    BUILDER_TITLE = By.XPATH, "//h1[text()='Соберите бургер']"

    INGREDIENT_CARD = By.XPATH, "//img[contains(@class, 'ingredient') and @alt]"
    COUNTER_INGREDIENT_ICON = By.CLASS_NAME, "counter_counter__num__3nue1"
    
    INGREDIENT_DETAIL_POPUP = By.XPATH, "//h2[text()='Детали ингредиента']"
    POPUP_CLOSE_BUTTON = By.XPATH, '//button[contains(@class, "Modal_modal__close")]'

    CONSTRUCTOR_CARD = By.CLASS_NAME, "constructor-element__row"
    ORDER_CONFIRMATION_BUTTON = By.XPATH, "//button[text()='Оформить заказ']"

    ORDER_CONFIRMATION_POPUP = By.XPATH, "//*[text()='Ваш заказ начали готовить']"

    ORDER_NUMBER = By.XPATH, "//h2[contains(@class, 'text_type_digits-large')]"
    
    
    
    