import data
import locators as l
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Test_login:

    def test_login_user(self,driver,registered_user_email):

        wait = WebDriverWait(driver, 30) 

        wait.until(EC.element_to_be_clickable(l.BUTTON_REGISTER)).click()

        wait.until(EC.element_to_be_clickable(l.FIELD_EMAIL)).send_keys(registered_user_email)
        wait.until(EC.element_to_be_clickable(l.FIELD_PASSWORD)).send_keys(data.PASSWORD)
        wait.until(EC.element_to_be_clickable(l.BUTTON_ENTER)).click()

        exit_button = wait.until(EC.element_to_be_clickable(l.BUTTON_EXIT_ACCOUNT))
        user_avatar = wait.until(EC.element_to_be_clickable(l.USER_AVATAR))
        
        assert exit_button.is_enabled()
        assert user_avatar.is_enabled()

    def test_logout_user(self,driver,registered_user_email):

        wait = WebDriverWait(driver, 30)

        wait.until(EC.element_to_be_clickable(l.BUTTON_REGISTER)).click()

        wait.until(EC.element_to_be_clickable(l.FIELD_EMAIL)).send_keys(registered_user_email)
        wait.until(EC.element_to_be_clickable(l.FIELD_PASSWORD)).send_keys(data.PASSWORD)
        wait.until(EC.element_to_be_clickable(l.BUTTON_ENTER)).click()

        wait.until(EC.element_to_be_clickable(l.BUTTON_EXIT_ACCOUNT)).click()

        register_button = wait.until(EC.element_to_be_clickable(l.BUTTON_REGISTER))
        
        assert register_button.is_enabled()
        assert len(driver.find_elements(*l.BUTTON_EXIT_ACCOUNT)) == 0
        assert len(driver.find_elements(*l.USER_AVATAR)) == 0
        
               