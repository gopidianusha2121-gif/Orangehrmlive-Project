from PageObjects.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class AddEmployeePage(BasePage):
    lnk_menu_PIM_xpath = (By.XPATH, "//a[@class='oxd-main-menu-item']//span[text()='PIM']")
    add_employee_topbar = (By.XPATH, "//a[text()='Add Employee']")

    txt_FirstName = (By.XPATH, "//input[@name='firstName']")
    txt_MiddleName = (By.XPATH, "//input[@name='middleName']")
    txt_LastName = (By.XPATH, "//input[@placeholder='Last Name']")

    txt_employee_id = (By.XPATH, "//label[text()='Employee Id']/following::input[1]")
    btn_Save = (By.XPATH, "//button[@type='submit']")

    def clickonPIM(self):
        self.wait_for_clickable(self.lnk_menu_PIM_xpath).click()

    def clickon_addemployee_topbar(self):
        self.wait_for_clickable(self.add_employee_topbar).click()

    def enter_firstname(self, firstname):
        self.wait_for_element(self.txt_FirstName).send_keys(firstname)

    def enter_middlename(self, middlename):
        self.wait_for_element(self.txt_MiddleName).send_keys(middlename)

    def enter_lastname(self, lastname):
        self.wait_for_element(self.txt_LastName).send_keys(lastname)

    def clear_employee_id(self):
        """
        IMPORTANT:
        Prevents 'Employee ID already exists' issue
        Forces OrangeHRM to auto-generate unique ID
        """
        field = self.wait_for_element(self.txt_employee_id)
        field.clear()

    def click_save(self):
        self.wait_for_clickable(self.btn_Save).click()



