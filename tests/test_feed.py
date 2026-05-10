from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.account_page import AccountPage
from pages.feed_page import FeedPage
import allure
from src.data import OrderData

class TestFeed:
    
    @allure. title("Переход в  Детали заказа")
    def test_open_ingredient_detail(self, driver):
        main_page = MainPage(driver)
        main_page.feed_button_click()
        
        feed_page = FeedPage(driver)
        feed_page.order_card_click()
        
        title = feed_page.order_detail_visibility()
        assert title.text == "Cостав"

    @allure. title("Заказ пользователя отображается в «История заказов» и в «Лента заказов»")
    def test_order_displayed_in_feed_and_order_history(self, driver):
        main_page = MainPage(driver)
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.login(OrderData.EMAIL_EXIST_USER, OrderData.PASSWORD_EXIST_USER)
        
        main_page.drag_ingredient_to_order()
        main_page.order_confirmation_button_click()
        
        order_id = main_page.get_order_number_popup()

        main_page.popup_close_button_click()
        main_page.feed_button_click()
        
        feed_page = FeedPage(driver)
        assert feed_page.is_order_number_displayed(order_id)
       
        main_page.account_button_click()
        account_page = AccountPage(driver)
        account_page.order_history_button_click()
        assert account_page.is_order_number_displayed(order_id)

    @allure. title("При создании нового заказа счётчик Выполнено за всё время увеличивается")
    def test_increase_total_completed_counter(self, driver):
        main_page = MainPage(driver)
        main_page.feed_button_click()

        feed_page = FeedPage(driver)
        total_completed_counter = feed_page.get_total_completed_counter()
        
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.login(OrderData.EMAIL_EXIST_USER, OrderData.PASSWORD_EXIST_USER)

        main_page.drag_ingredient_to_order()
        main_page.order_confirmation_button_click()
        main_page.popup_close_button_click()
        
        main_page.feed_button_click()
        new_total_completed_counter = feed_page.get_total_completed_counter()
        
        assert new_total_completed_counter > total_completed_counter

    @allure. title("При создании нового заказа счётчик Выполнено за сегодня увеличиваетсяя")
    def test_increase_today_completed_counter(self, driver):
        main_page = MainPage(driver)
        main_page.feed_button_click()

        feed_page = FeedPage(driver)
        total_completed_counter = feed_page.get_today_completed_counter()
        
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.login(OrderData.EMAIL_EXIST_USER, OrderData.PASSWORD_EXIST_USER)

        main_page.drag_ingredient_to_order()
        main_page.order_confirmation_button_click()
        main_page.popup_close_button_click()

        main_page.feed_button_click()
        main_page.account_button_click()
        main_page.feed_button_click()

        new_total_completed_counter = feed_page.get_today_completed_counter()
        
        assert new_total_completed_counter > total_completed_counter
      
    @allure. title("После оформления заказа его номер появляется в разделе В работе")
    def test_new_order_in_process(self, driver):
        main_page = MainPage(driver)
        main_page.account_button_click()

        login_page = LoginPage(driver)
        login_page.login(OrderData.EMAIL_EXIST_USER, OrderData.PASSWORD_EXIST_USER)
        
        main_page.drag_ingredient_to_order()
        main_page.order_confirmation_button_click()
        
        order_id = main_page.get_order_number_popup()

        main_page.popup_close_button_click()
        main_page.feed_button_click()
        
        feed_page = FeedPage(driver)
        assert feed_page.is_order_in_process_displayed(order_id)
          