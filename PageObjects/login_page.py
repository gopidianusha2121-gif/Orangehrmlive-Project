from selenium.webdriver.common.by import By
from PageObjects.base_page import BasePage


class LoginPage(BasePage):
    # Storing locators of elements on login page
    username_textbox = (By.XPATH, "//input[@placeholder='Username']")
    password_textbox = (By.NAME, "password")
    login_button = (By.CSS_SELECTOR, "button[type='submit']")
    page_header = (By.XPATH,"//h6[text()='Dashboard']")
    error_message = (By.XPATH, "//p[text()='Invalid credentials']")
    forgot_password_link = (By.XPATH, "//div[@class='orangehrm-login-forgot']")

    def enter_username(self, username):
        # using the method from BasePage to find the element
        self.wait_for_element(self.username_textbox).send_keys(username)

    def enter_password(self, password):
        self.wait_for_element(self.password_textbox).send_keys(password)

    def click_login(self):
        self.wait_for_element(self.login_button).click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    # returns Dashboard header text on successful login
    def login_success(self):
        return self.get_text(self.page_header)

    # returns error message text on failed login
    def get_error_message(self):
        return self.wait_for_element(self.error_message).text



