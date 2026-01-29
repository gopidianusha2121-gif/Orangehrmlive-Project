import pytest
from selenium import webdriver
from PageObjects.login_page import LoginPage
from Testdata.AdminData import AdminData

@pytest.fixture(scope="session")  # same url for all tests
def base_url():
    return "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"


def pytest_addoption(parser):  # this takes the browser value from hook/commandline
    parser.addoption("--browser")


@pytest.fixture()  # this returns browser value to driver method
def browser(request):
    return request.config.getoption("--browser")


@pytest.fixture(scope="function")  # fresh browser for each test
def driver(browser):
    if browser == 'chrome':
        driver = webdriver.Chrome()
    elif browser == 'firefox':
        driver = webdriver.Firefox()
    else:
        driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def login_page(driver, base_url):
    driver.get(base_url)
    return LoginPage(driver)  # Create and return page object


@pytest.fixture(scope="function")
def auto_login(driver,base_url):
    driver.get(base_url)
    login_page = LoginPage(driver)
    login_page.login("Admin", "admin123")
    return driver


############ PYTEST HTML REPORT ##################
# This is a hook to modify environment info
@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop("Plugins", None)  # deletes the plugins info
    metadata.pop("JAVA_HOME", None)
    metadata['Project name'] = 'Orangehrmlive'
    metadata['Tester'] = 'Anusha'


@pytest.fixture(params=AdminData.test_admin_data)
def get_admin_data(request):
    return request.param
