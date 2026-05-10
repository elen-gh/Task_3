from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.account_page import AccountPage
import allure
from src.data import OrderData


class TestAccount:

    @allure. title("Переход в Личный кабинет")
    def test_redirect_profile(self, driver):
        main_page = MainPage(driver)
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.login(OrderData.EMAIL_EXIST_USER, OrderData.PASSWORD_EXIST_USER)
        
        main_page.builder_title_visibility()
        main_page.account_button_click()
        
        current_url = login_page.wait_for_new_window_and_check_url(OrderData.expected_url_profile)
        assert "profile" in current_url

    @allure. title("Переход в История заказов")
    def test_redirect_order_history(self, driver):
        main_page = MainPage(driver)
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.login(OrderData.EMAIL_EXIST_USER, OrderData.PASSWORD_EXIST_USER)
        
        main_page.builder_title_visibility()
        main_page.account_button_click()

        account_page = AccountPage(driver)
        account_page.order_history_button_click()
        
        current_url = account_page.wait_for_new_window_and_check_url(OrderData.expected_url_order_history)
        assert "order-history" in current_url

    @allure. title("Выход из аккаунта")
    def test_logout(self, driver):
        main_page = MainPage(driver)
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.login(OrderData.EMAIL_EXIST_USER, OrderData.PASSWORD_EXIST_USER)
        
        main_page.builder_title_visibility()
        main_page.account_button_click()
        
        account_page = AccountPage(driver)
        account_page.logout_button_click()
        
        current_url = login_page.wait_for_new_window_and_check_url(OrderData.expected_url_login)
        assert "login" in current_url