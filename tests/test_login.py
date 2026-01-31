from dotenv import load_dotenv
from pages.login_page import LoginPage
from utils.config import BASE_URL, USERNAME, PASSWORD
load_dotenv()

def test_valid_login(driver):
    driver.get(BASE_URL)
    login = LoginPage(driver)
    login.login(USERNAME, PASSWORD)
    assert "inventory" in driver.current_url

    