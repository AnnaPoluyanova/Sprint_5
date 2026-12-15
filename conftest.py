import time
import data
import pytest
import locators as l
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture 

def driver(): 

    driver = webdriver.Chrome() 
    yield driver
    driver.quit()

@pytest.fixture 
def registered_user_email(driver):

    driver.get(data.URL)

    wait = WebDriverWait(driver, 30)

    unique_email = f"plouyanova_{int(time.time())}@gmail.com"

    wait.until(EC.element_to_be_clickable(l.BUTTON_REGISTER)).click()
    wait.until(EC.element_to_be_clickable(l.BUTTON_NO_ACCOUNT)).click()
    
    wait.until(EC.element_to_be_clickable(l.FIELD_EMAIL)).send_keys(unique_email)       
    driver.find_element(*l.FIELD_PASSWORD).send_keys(data.PASSWORD)
    driver.find_element(*l.FIELD_CONFIRM_PASSWORD).send_keys(data.PASSWORD)  

    driver.find_element(*l.BUTTON_CREATE_ACCOUNT).click()

    wait.until(EC.element_to_be_clickable(l.BUTTON_EXIT_ACCOUNT)).click()

    return unique_email






