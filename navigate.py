import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


class Navigation:
    def __init__(self):
        self.driver = None

    def open(self):
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.get("https://www.demoblaze.com/index.html")
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

        # --- Signup ---
        self.driver.find_element(By.ID, "signin2").click()
        self.driver.find_element(By.ID, "sign-username").send_keys("shams453")
        self.driver.find_element(By.ID, "sign-password").send_keys("Asdrewq@3")
        self.driver.find_element(By.XPATH, "//button[contains(text(), 'Sign up')]").click()

        # ✅ Wait for alert (max 5 seconds), handle gracefully
        try:
            WebDriverWait(self.driver, 5).until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            print("Signup Alert:", alert.text)
            alert.accept()
        except:
            print("No alert appeared after signup")

        # --- Login ---
        self.driver.find_element(By.ID, "login2").click()
        self.driver.find_element(By.ID, "loginusername").send_keys("shams453")
        self.driver.find_element(By.ID, "loginpassword").send_keys("Asdrewq@3")
        self.driver.find_element(By.XPATH, "//button[contains(text(), 'Log in')]").click()

        # ✅ Wait for login alert
        try:
            WebDriverWait(self.driver, 5).until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            print("Login Alert:", alert.text)
            alert.accept()
        except:
            print("No alert appeared after login")

        return self.driver
