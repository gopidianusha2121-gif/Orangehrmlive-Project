from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from PageObjects.base_page import BasePage


class JobDetailsPage(BasePage):
    job_title_dropdown = (By.NAME, "jobTitle")
    employment_status_dropdown = (By.NAME, "employmentStatus")
    job_category_dropdown = (By.NAME, "jobCategory")
    joined_date_field = (By.NAME, "joinedDate")
    location_dropdown = (By.NAME, "location")
    save_button = (By.CSS_SELECTOR, "button[type='submit']")

    def select_job_title(self, title):
        element = self.wait_for_element(self.job_title_dropdown)
        Select(element).select_by_visible_text(title)

    def select_employment_status(self, status):
        element = self.wait_for_element(self.employment_status_dropdown)
        Select(element).select_by_visible_text(status)

    def select_job_category(self, category):
        element = self.wait_for_element(self.job_category_dropdown)
        Select(element).select_by_visible_text(category)

    def enter_joined_date(self, date):
        self.wait_for_element(self.joined_date_field).send_keys(date)

    def select_location(self, location):
        element = self.wait_for_element(self.location_dropdown)
        Select(element).select_by_visible_text(location)

    def click_save(self):
        self.wait_for_clickable(self.save_button).click()
