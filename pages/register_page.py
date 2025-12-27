from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class RegisterPage:
    URL = "https://phptravels.net/signup"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)

    def _safe_find(self, by, value):
        try:
            return self.wait.until(EC.presence_of_element_located((by, value)))
        except TimeoutException:
            return None

    def _safe_input(self, by, value, text):
        el = self._safe_find(by, value)
        if el:
            el.clear()
            el.send_keys(text)

    def _safe_click(self, by, value):
        el = self._safe_find(by, value)
        if el:
            el.click()

    # ===== form =====
    def fill_firstname(self, v): self._safe_input(By.NAME, "first_name", v)
    def fill_lastname(self, v): self._safe_input(By.NAME, "last_name", v)
    def fill_email(self, v): self._safe_input(By.NAME, "email", v)
    def fill_password(self, v): self._safe_input(By.NAME, "password", v)
    def fill_confirm(self, v): self._safe_input(By.NAME, "confirm_password", v)

    def submit(self):
        self._safe_click(By.ID, "submitBTN")

    # ===== verify =====
    def is_success(self):
        return "login" in self.driver.current_url or "account" in self.driver.current_url

    def still_on_signup(self):
        return "signup" in self.driver.current_url

    def has_error(self):
        return len(self.driver.find_elements(By.CLASS_NAME, "invalid-feedback")) > 0
