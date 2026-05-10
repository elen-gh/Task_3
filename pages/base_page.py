from allure import step
from src.config import Config
from selenium.webdriver.support.ui import WebDriverWait 
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver 


class BasePage:
    TIMEOUT = Config.TIMEOUT 
    
    def __init__(self, driver: WebDriver):
        self.driver = driver

    def find_element(self, locator, timeout=TIMEOUT):
        with step(f"Find element {locator}"):
            return WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
        
    def click_element(self, locator, timeout=TIMEOUT):
        with step(f"Click to {locator}"):
            button = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].click();", button)        
    
    def click_nativ_element(self, locator, timeout=TIMEOUT):
        with step(f"Click to {locator}"):
            element = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
            element.click() 

    def enter_text(self, locator, text, timeout=TIMEOUT):
        with step(f"Fill text {text} into field with locator {locator}"):
            field = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].click();", field) 
            field.send_keys(text)

    def wait_for_element_visible(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
    
    def wait_for_url_contains(self, url_part, timeout=TIMEOUT):
        with step(f"Wait for URL: {url_part}"):
            return WebDriverWait(self.driver, timeout).until(lambda driver: url_part in driver.current_url)

    def wait_for_new_window_and_check_url(self, expected_url_part):
        with step(f"Check URL: {expected_url_part}"):
            self.wait_for_url_contains(expected_url_part)
            return self.driver.current_url 

    def switch_to_last_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def get_current_url(self):
        return self.driver.current_url
    
    def wait_for_text_to_be_present(self, locator, text, timeout=TIMEOUT):
        with step(f"Wait for text '{text}' in element {locator}"):
            return WebDriverWait(self.driver, timeout).until(EC.text_to_be_present_in_element(locator, text))
        
    def wait_for_invisibility(self, locator, timeout=10):
        with step(f"Wait for invisible element: {locator}"):
            return WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))
        
    def get_element_text_dynamic(self, locator, timeout=10):
        element = self.wait_for_element_visible(locator, timeout)
        WebDriverWait(self.driver, timeout).until(lambda driver: element.text != "0000" and element.text.strip() != "")
        return element.text.strip()
    
    def get_counter_dynamic(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(lambda d: d.find_element(*locator).text.strip() not in ["9999", ""])
        counter_text = self.driver.find_element(*locator).text.strip()
        return int(counter_text)