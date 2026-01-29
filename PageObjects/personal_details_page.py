from selenium.webdriver.common.by import By
from PageObjects.base_page import BasePage


class PersonalDetailsPage(BasePage):
    gender_male_radio = (By.XPATH, "//input[@value='1']")
    gender_female_radio = (By.XPATH, "//input[@value='2']")

    marital_status_dropdown = (By.XPATH, "//label[text()='Marital Status']/following::div[1]")
    nationality_dropdown = (By.XPATH, "//label[text()='Nationality']/following::div[1]")

    # marital_status_dropdown = (By.NAME, "maritalStatus")
    # nationality_dropdown = (By.NAME, "nationality")
    save_button = (By.CSS_SELECTOR, "button[type='submit']")
    header = (By.XPATH, "//h6[text()='Personal Details']")
    dob = (By.XPATH, "//label[text()='Date of Birth']/following::input[1]")

    def wait_until_page_loaded(self):
        self.wait_for_element(self.header)

    def enter_dob(self, dob):
        self.set_date_by_js(self.dob, dob)
        self.wait_until_page_loaded()

    def select_gender(self, gender):
        if gender.lower() == "male":
            element = self.wait_for_clickable(self.gender_male_radio)
        else:
            element = self.wait_for_clickable(self.gender_female_radio)

        # Scroll into view before clicking
        #self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        element.click()

    def select_marital_status(self, status):
        self.wait_for_clickable(self.marital_status_dropdown).click()
        option = (By.XPATH, f"//span[text()='{status}']")
        self.wait_for_clickable(option).click()

    def select_nationality(self, nationality):
        self.wait_for_clickable(self.nationality_dropdown).click()
        option = (By.XPATH, f"//span[text()='{nationality}']")
        self.wait_for_clickable(option).click()

    def click_save(self):
        self.wait_for_clickable(self.save_button).click()
