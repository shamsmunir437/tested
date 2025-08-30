import time

import pytest
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from self import self
from webdriver_manager.chrome import ChromeDriverManager


class Checkout:
    def __init__(self,driver):
        self.driver=driver
    @pytest.mark.smoke("This is smoke test")
    def Check(self):
        self.driver.find_element(By.LINK_TEXT, "Cart").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH,"//button[@class='btn btn-success']").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH,"//input[@id='name']").send_keys("Shams")
        self.driver.find_element(By.XPATH, "//input[@id='country']").send_keys("Pakistan")
        self.driver.find_element(By.XPATH, "//input[@id='city']").send_keys("Shakargarh")
        self.driver.find_element(By.XPATH, "//input[@id='card']").send_keys("Allied Bank")
        time.sleep(2)
        self.driver.execute_script("window.scrollBy(0, 300);")
        self.driver.find_element(By.XPATH, "//input[@id='month']").send_keys("August")
        self.driver.find_element(By.XPATH, "//input[@id='year']").send_keys("2025")
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//button[contains(text(), 'Purchase')]").click()
        time.sleep(5)
        self.driver.find_element(By.XPATH, "//button[normalize-space()='OK']").click()
        self.driver.close()
        self.driver.quit()