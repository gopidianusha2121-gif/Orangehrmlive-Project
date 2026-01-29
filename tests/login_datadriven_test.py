import time
from utilities import XLutils
from utilities.customlogger import LogGen

logger = LogGen.loggen()

class Test_003_login:
    path = ".//Testdata/Logintestdata.xlsx"
    # Testing login with invalid credentials from excel sheet
    def test_login_ddt(self, login_page):
        self.rows = XLutils.get_row_count(self.path, 'Sheet1')
        print("number of rows : ", self.rows)

        for r in range(2, self.rows + 1):
            self.user = XLutils.read_data(self.path, 'Sheet1', r, 1)
            self.password = XLutils.read_data(self.path, 'Sheet1', r, 2)

            login_page.enter_username(self.user)
            login_page.enter_password(self.password)
            login_page.click_login()
            time.sleep(3)

            expected_message = "Invalid credentials"
            error_message = login_page.get_error_message()
            if error_message == expected_message:
                logger.info("***** Test passed with error message******")
                assert True
            else:
                logger.info("***** Test failed ******")
                assert False

