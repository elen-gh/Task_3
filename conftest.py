import pytest
from selenium import webdriver
from src.config import Config

@pytest.fixture( 
    params=["chrome", "firefox"])

def driver(request):
    browser_name = request.param
    browser = None
    if browser_name == "chrome":
        browser = webdriver.Chrome()
        
    elif browser_name == "firefox":
        browser = webdriver.Firefox()
    else:
        ValueError("Can't create instance for this browser param")
    browser.maximize_window()
    browser.get(Config.BASE_URL)
    yield browser
    browser.quit()