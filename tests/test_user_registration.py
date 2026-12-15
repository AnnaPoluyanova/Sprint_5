import time
import data
import locators as l
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestRegistration:        

    def test_registration_success(self, driver):  
        
        driver.get(data.URL)

        wait = WebDriverWait(driver, 30)

        wait.until(EC.element_to_be_clickable(l.BUTTON_REGISTER)).click()
        wait.until(EC.element_to_be_clickable(l.BUTTON_NO_ACCOUNT)).click()

        new_email = f"plouyanova{int(time.time())}@gmail.com"

        wait.until(EC.element_to_be_clickable(l.FIELD_EMAIL)).send_keys(new_email)

        driver.find_element(*l.FIELD_PASSWORD).send_keys(data.PASSWORD)
        driver.find_element(*l.FIELD_CONFIRM_PASSWORD).send_keys(data.PASSWORD)

        wait.until(EC.element_to_be_clickable(l.BUTTON_CREATE_ACCOUNT)).click()

        exit_button = wait.until(EC.element_to_be_clickable(l.BUTTON_EXIT_ACCOUNT))
        user_avatar = wait.until(EC.element_to_be_clickable(l.USER_AVATAR))

        assert exit_button.is_enabled()
        assert user_avatar.is_enabled()

    def test_registration_wrong_email_error(self,driver): 

        driver.get(data.URL)

        wait = WebDriverWait(driver, 30)

        wait.until(EC.element_to_be_clickable(l.BUTTON_REGISTER)).click()
        wait.until(EC.element_to_be_clickable(l.BUTTON_NO_ACCOUNT)).click()

        wait.until(EC.visibility_of_element_located(l.FIELD_CONFIRM_PASSWORD))
        wait.until(EC.element_to_be_clickable(l.FIELD_EMAIL))   
        driver.find_element(*l.FIELD_EMAIL).send_keys("plouyanova")

        wait.until(EC.element_to_be_clickable(l.BUTTON_CREATE_ACCOUNT)).click()

        error_elements = wait.until(EC.visibility_of_all_elements_located(l.ERROR_FIELDS))
        error = wait.until(EC.visibility_of_element_located(l.ERROR))

        assert len(error_elements) == 3
        assert error.is_displayed()        

    def test_registration_already_registered_error(self, driver, registered_user_email):

        wait = WebDriverWait(driver, 30)

        wait.until(EC.element_to_be_clickable(l.BUTTON_REGISTER)).click()
        wait.until(EC.element_to_be_clickable(l.BUTTON_NO_ACCOUNT)).click()

        wait.until(EC.visibility_of_element_located(l.FIELD_CONFIRM_PASSWORD))

        wait.until(EC.element_to_be_clickable(l.FIELD_EMAIL)).send_keys(registered_user_email)
        driver.find_element(*l.FIELD_PASSWORD).send_keys(data.PASSWORD)
        driver.find_element(*l.FIELD_CONFIRM_PASSWORD).send_keys(data.PASSWORD)

        wait.until(EC.element_to_be_clickable(l.BUTTON_CREATE_ACCOUNT)).click()

        error_elements = wait.until(EC.visibility_of_all_elements_located(l.ERROR_FIELDS))
        error = wait.until(EC.visibility_of_element_located(l.ERROR))

        assert len(error_elements) == 3
        assert error.is_displayed()

        