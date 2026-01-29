import time

from PageObjects.job_details_page import JobDetailsPage
from PageObjects.personal_details_page import PersonalDetailsPage
from PageObjects.add_employee_page import AddEmployeePage
from utilities.customlogger import LogGen

logger = LogGen.loggen()


def test_add_employee(login_page, driver):
    logger.info("****** Test Add Employee Started ******")
    # -------- LOGIN --------
    login_page.login("Admin", "admin123")
    assert login_page.get_text(login_page.page_header) == "Dashboard"
    logger.info("Login successful")

    # -------- ADD EMPLOYEE --------
    add_emp = AddEmployeePage(driver)
    add_emp.clickonPIM()
    add_emp.clickon_addemployee_topbar()

    add_emp.enter_firstname("manoj")
    add_emp.enter_middlename("raj")
    add_emp.enter_lastname("varma")
    logger.info("Entered employee name details")
    #add_emp.clear_employee_id()
    add_emp.click_save()
    time.sleep(10)
    logger.info("clicked save")

    # # ---------- PERSONAL DETAILS ----------
    # personal_page = PersonalDetailsPage(driver)
    # personal_page.wait_until_page_loaded()
    #
    # personal_page.enter_dob("1994-05-15")
    # logger.info("entered DOB")
    #
    # personal_page.select_gender("Female")
    # logger.info("entered gender")
    #
    # personal_page.select_marital_status("Single")
    # logger.info("entered marital status")
    #
    # personal_page.select_nationality("Indian")
    # personal_page.click_save()
    # logger.info("Personal details filled")
    #
    # # ---------- JOB DETAILS ----------
    # job_page = JobDetailsPage(driver)
    # job_page.wait_until_page_loaded()
    #
    # job_page.select_job_title("QA Lead")
    # job_page.select_employment_status("Full-Time Permanent")
    # job_page.select_job_category("Professional")
    # job_page.enter_joined_date("2023-06-01")
    # job_page.select_location("New York Sales Office")
    # job_page.click_save()
    # logger.info("Job details filled")
    # time.sleep(5)
    # # ---------- VERIFICATION ----------
    # # For now, simple URL check (you can add more specific verification)
    # assert "viewJobDetails" in driver.current_url or "viewPersonalDetails" in driver.current_url
    # logger.info("Employee creation with personal & job details successful")
    # logger.info("****** Test Add Employee Finished ******")
