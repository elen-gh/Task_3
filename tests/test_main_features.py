from pages.main_page import MainPage
from pages.login_page import LoginPage
import allure
from src.data import OrderData

class TestAccount:

    @allure. title("Переход в Ленту заказов")
    def test_redirect_feed(self, driver):
        main_page = MainPage(driver)
        main_page.feed_button_click()
        
        current_url = main_page.wait_for_new_window_and_check_url(OrderData.expected_url_feed)
        assert "feed" in current_url

    @allure. title("Переход в Конструктор")
    def test_redirect_builder(self, driver):
        main_page = MainPage(driver)
        main_page.feed_button_click()
        main_page.builder_button_click()
        
        title = main_page.builder_title_visibility()
        assert title.text == "Соберите бургер"

    @allure. title("Переход в Детали ингредиента")
    def test_open_ingredient_detail(self, driver):
        main_page = MainPage(driver)
        main_page.ingredient_card_click()
        
        title = main_page.ingredient_detail_visibility()
        assert title.text == "Детали ингредиента"

    @allure. title("Детали ингредиента закрываются кликом по крестику")
    def test_close_ingredient_detail(self, driver):
        main_page = MainPage(driver)
        main_page.ingredient_card_click()
        main_page.ingredient_detail_visibility()
        main_page.popup_close_button_click()

        assert main_page.ingredient_detail_invisibility()

    @allure. title("Увеличивается каунтер ингредиента при добавлении в заказ")
    def test_increase_ingredient_counter(self, driver):
        main_page = MainPage(driver)
        main_page.drag_ingredient_to_order()

        new_count = main_page.get_ingredient_count()
        assert new_count == "2"

    @allure. title("Залогиненный пользователь может оформить заказ")
    def test_order_auth_user(self, driver):
        main_page = MainPage(driver)
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.login(OrderData.EMAIL_EXIST_USER, OrderData.PASSWORD_EXIST_USER)
        
        main_page.drag_ingredient_to_order()
        main_page.order_confirmation_button_click()
        info = main_page.order_confirmation_visibility()
        assert info.text == "Ваш заказ начали готовить"
        