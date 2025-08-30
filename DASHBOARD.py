import time

import pytest
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


class Dashboard:
    @pytest.mark.regression("This is regression test")
    def View(self):
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.get("https://www.demoblaze.com/index.html#")
        self.driver.maximize_window()
        time.sleep(5)
        self.driver.execute_script("window.scrollBy(0, 500);")  # scroll down 500px
        self.driver.find_element(By.PARTIAL_LINK_TEXT, "Samsung").click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//a[normalize-space()='Add to cart']").click()
        time.sleep(5)
        alert=Alert(self.driver)
        alert.accept()
        time.sleep(1)
        return self.driver