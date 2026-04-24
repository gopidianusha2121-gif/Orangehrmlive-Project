import pytest
from utilities.customlogger import LogGen

logger = LogGen.loggen()


# ----- VALID LOGIN TEST -----
@pytest.mark.smoke
@pytest.mark.parametrize("username,password", [("Admin", "admin123")])
# here we are passing login_page fixture from conftest.py which will
# create an object of Loginpage class from  login_page.py and initialize driver
def test_valid_login(login_page, username, password):
    logger.info("******Testing login with valid data******")
    login_page.login(username, password)
    if login_page.get_text(login_page.page_header) == "Dashboard":
        assert True
        logger.info("******Test passed ******")
    else:
        logger.error("******Test Failed even with valid data ******")
        assert False


# ----- INVALID LOGIN TESTS -----
@pytest.mark.regression
@pytest.mark.parametrize("username,password", [
    ("Admin", "pass123"),
    ("admin123", "admin123"),
    ("admin123", "pass123")])
def test_invalid_login(login_page, username, password):
    login_page.login(username, password)
    expected_message = "Invalid credentials"
    error_message = login_page.get_error_message()
    assert error_message == expected_message
    print(f"Invalid Login verified: {error_message}")
