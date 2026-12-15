import data
import locators as l
from random import randint
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Test_ads:

    def test_creating_ad_authorized_user(self,driver,registered_user_email):

        wait = WebDriverWait(driver, 30)   

        price = "500"
        title = f"Тестовый товар {randint(1, 1000)}"
        description = " Описание товара"

        wait.until(EC.element_to_be_clickable(l.BUTTON_REGISTER)).click()

        wait.until(EC.element_to_be_clickable(l.FIELD_EMAIL)).send_keys(registered_user_email)
        wait.until(EC.element_to_be_clickable(l.FIELD_PASSWORD)).send_keys(data.PASSWORD)
        wait.until(EC.element_to_be_clickable(l.BUTTON_ENTER)).click()

        wait.until(EC.element_to_be_clickable(l.BUTTON_EXIT_ACCOUNT))

        wait.until(EC.element_to_be_clickable(l.BUTTON_POST_AD)).click()

        wait.until(EC.visibility_of_element_located(l.FIELD_NAME)).send_keys(title)
       
        wait.until(EC.element_to_be_clickable(l.FIELD_DESCRIPTION)).send_keys(description)
        wait.until(EC.element_to_be_clickable(l.FIELD_PRICE)).send_keys(price)
        
        wait.until(EC.element_to_be_clickable(l.BUTTON_CATEGORY)).click()
        wait.until(EC.element_to_be_clickable(l.CATEGORY)).click()

        wait.until(EC.element_to_be_clickable(l.RADIOBUTTON_CITY)).click()
        wait.until(EC.element_to_be_clickable(l.CITY)).click()

        wait.until(EC.element_to_be_clickable(l.CONDITION)).click()

        wait.until(EC.element_to_be_clickable(l.BUTTON_TO_PUBLISH)).click()

        wait.until(EC.invisibility_of_element_located(l.BUTTON_TO_PUBLISH))

        driver.execute_script("window.scrollTo(0, 0);")
        wait.until(EC.element_to_be_clickable(l.USER_AVATAR)).click()

        wait.until(EC.visibility_of_element_located(l.CARD))

        card_title = wait.until(EC.visibility_of_element_located(l.CARD_TITLE)).text
        card_price = wait.until(EC.visibility_of_element_located(l.CARD_PRICE)).text
        card_city = wait.until(EC.visibility_of_element_located(l.CARD_CITY)).text

        assert card_title == title
        assert price in card_price
        assert card_city == "Новосибирск" 

    def test_creating_ad_unauthorized_user(self, driver):

        wait = WebDriverWait(driver, 30)

        driver.get(data.URL)

        wait.until(EC.element_to_be_clickable(l.BUTTON_POST_AD)).click()

        modal_window = wait.until(EC.visibility_of_element_located(l.MODAL_WINDOW))
        modal_title = driver.find_element(*l.MODAL_TITLE)
        expected_text = "Чтобы разместить объявление, авторизуйтесь"
        
        assert modal_window.is_displayed()
        assert modal_title.text == expected_text

        