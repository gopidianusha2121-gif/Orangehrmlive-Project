from selenium.webdriver.common.by import By
from PageObjects.base_page import BasePage


class AdminPage(BasePage):
    admin_link = (By.LINK_TEXT, "Admin")
    add_btn = (By.XPATH, "//button[@class ='oxd-button oxd-button--medium oxd-button--secondary']")

    user_role = (By.XPATH, "//div[@class='oxd-grid-2 orangehrm-full-width-grid']//div[1]//div[1]//div[2]//div[1]//div[1]//div[1]")
    employee_name = (By.XPATH, "// input[ @ placeholder = 'Type for hints...']")
    status = (By.XPATH, "//div[3]//div[1]//div[2]//div[1]//div[1]//div[1]")

    username_txt = (By.XPATH,
                    "//div[@class='oxd-form-row']//div[@class='oxd-grid-2 orangehrm-full-width-grid']//div[@class='oxd-grid-item oxd-grid-item--gutters']//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@class='oxd-input oxd-input--active']")
    password_txt = (By.XPATH,
                    "//div[@class='oxd-grid-item oxd-grid-item--gutters user-password-cell']//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@type='password']")
    confirm_password_txt = (By.XPATH,
                            "//div[@class='oxd-grid-item oxd-grid-item--gutters']//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@type='password']")
    save_btn = (By.CSS_SELECTOR, "button[type='submit']")

    def click_admin(self):
        link = self.wait_for_clickable(self.admin_link)
        link.click()

    def click_add(self):
        add = self.wait_for_clickable(self.add_btn)
        add.click()




