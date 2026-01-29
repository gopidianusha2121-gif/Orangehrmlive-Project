from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By



class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def wait_for_element(self, locator):
        # find the element using locator tuple returns the element when it is visible
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        # Wait until the element is clickable
        return self.wait.until(EC.element_to_be_clickable(locator))

    def element_existence(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def get_text(self, locator):
        return self.wait_for_element(locator).text

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_loader_to_disappear(self):
        loader = (By.CSS_SELECTOR, ".oxd-loading-spinner")
        try:
            self.wait.until(EC.invisibility_of_element_located(loader))
        except Exception as e:
            print(f"Loader wait skipped or failed: {e}")

    def set_date_by_js(self, locator, value):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("""
                arguments[0].removeAttribute('readonly');
                arguments[0].value = arguments[1];
                arguments[0].dispatchEvent(new Event('change'));
            """, element, value)


