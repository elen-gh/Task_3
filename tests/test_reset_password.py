from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
import allure
import time
from src.data import OrderData

class TestResetPassword:

    @allure. title("Редирект на страницу восстановления пароля")
    def test_redirect_forgot_password_page(self, driver):
        main_page = MainPage(driver)
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.reset_password_button_click()

        current_url = login_page.wait_for_new_window_and_check_url(OrderData.expected_url_forgot)
        assert "forgot-password" in current_url

    @allure. title("Редирект на страницу ввода нового пароля")
    def test_redirect_reset_password_page(self, driver):
        main_page = MainPage(driver)
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.reset_password_button_click()
   
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.fill_email_for_reset_password(OrderData.EMAIL_EXIST_USER)
        
        forgot_password_page.confirmation_reset_button_click()
        
        current_url = forgot_password_page.wait_for_new_window_and_check_url(OrderData.expected_url_reset)
        assert "reset-password" in current_url


    @allure. title("Клик по кнопке показать/скрыть пароль подсвечивает поле")
    def test_password_visibility_toggle_activates_highlight(self, driver):
        main_page = MainPage(driver)
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.reset_password_button_click()
   
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.fill_email_for_reset_password(OrderData.EMAIL_EXIST_USER)
        forgot_password_page.confirmation_reset_button_click()
        
        reset_password_page = ResetPasswordPage(driver)
        container = reset_password_page.reset_password_field_find()
        reset_password_page.password_visibility_toggle_click()
        time.sleep(1)
        classes = container.get_attribute("class")
        assert "input_status_active" in classes
        


       

    