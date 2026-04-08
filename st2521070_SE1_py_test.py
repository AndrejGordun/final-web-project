import pytest
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


class TestTechWorld:
    @pytest.fixture(scope="class")
    def setup(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = "file://" + os.path.join(current_dir, "index.html")

        options = webdriver.ChromeOptions()

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        driver.implicitly_wait(5)
        driver.maximize_window()
        driver.get(file_path)

        yield driver
        driver.quit()

    def test_1_login(self, setup):
        driver = setup
        driver.find_element(By.ID, "username").send_keys("admin")
        driver.find_element(By.ID, "password").send_keys("@Dm1n")
        driver.find_element(By.XPATH, "//button[text()='Login']").click()

        app_div = driver.find_element(By.ID, "app")
        assert "hidden" not in app_div.get_attribute("class"), "The application did not load after logging in"

    def test_2_navigation(self, setup):
        driver = setup
        tabs = ["Lenses", "Contact", "Cameras"]
        for tab_name in tabs:
            tab_button = driver.find_element(By.XPATH, f"//nav//button[text()='{tab_name}']")
            tab_button.click()

            section_id = tab_name.lower()
            section = driver.find_element(By.ID, section_id)
            assert "hidden" not in section.get_attribute("class"), f"Section {tab_name} did not appear"

    def test_3_contact_form(self, setup):
        driver = setup
        driver.find_element(By.XPATH, "//button[text()='Contact']").click()

        driver.find_element(By.ID, "name").send_keys("Ivan Ivanov")
        driver.find_element(By.ID, "email").send_keys("ivan@test.com")
        driver.find_element(By.ID, "phone").send_keys("+359888123456")
        driver.find_element(By.ID, "message").send_keys("Hello, this is a selenium test message.")

        send_btn = driver.find_element(By.XPATH, "//button[text()='Send Message']")
        assert send_btn.is_enabled()
        send_btn.click()

    def test_4_logout(self, setup):
        driver = setup
        logout_btn = driver.find_element(By.CLASS_NAME, "logout")
        logout_btn.click()

        login_page = driver.find_element(By.ID, "loginPage")
        assert "hidden" not in login_page.get_attribute("class"), "Logging out didn't work"