
BUTTON_REGISTER = ("xpath", "//button[text()='Вход и регистрация']") 
BUTTON_ENTER = ("xpath", "//button[text()='Войти']")
BUTTON_NO_ACCOUNT = ("xpath", "//button[text()='Нет аккаунта']") 
BUTTON_CREATE_ACCOUNT = ("xpath", "//button[text()='Создать аккаунт']")
BUTTON_EXIT_ACCOUNT = ("xpath","//button[text()='Выйти']")
USER_AVATAR = ("xpath", "//button[@class ='circleSmall']")
BUTTON_TO_PUBLISH = ("xpath", "//button[text()='Опубликовать']")
BUTTON_POST_AD = ("xpath", "//button[text()='Разместить объявление']")

FIELD_EMAIL = ("xpath", "//input[@name='email']") 
FIELD_PASSWORD = ("xpath", "//input[@name='password']") 
FIELD_CONFIRM_PASSWORD = ("xpath", "//input[@name='submitPassword']") 

FIELD_NAME = ("xpath", "//input[@name='name']")
FIELD_DESCRIPTION = ("xpath", "//textarea[@name='description']")
FIELD_PRICE = ("xpath", "//input[@name='price']")

ERROR_FIELDS = ("xpath", "//form//div[contains(@class, 'inputError')]")
ERROR = ("xpath", "//span[text()='Ошибка']")

BUTTON_CATEGORY = ("xpath", "//input[@name='category']/parent::div/button")
CATEGORY = ("xpath", "//span[text()='Книги']/parent::button")

RADIOBUTTON_CITY = ("xpath", "//input[@name='city']/parent::div/button")
CITY = ("xpath", "//span[text()='Новосибирск']/parent::button")

CONDITION =  ("xpath", "//label[text()='Б/У']/parent::div/div")

BLOCK_MY_ADS = ("xpath", "//h1[text()='Мои объявления']")
CARD = ("xpath", "//div[contains(@class, 'card')]") 
CARD_TITLE = ("xpath", "//div[@class='card']//h2") 
CARD_PRICE = ("xpath", "//div[@class = 'price']/h2")
CARD_CITY = ("xpath", "//div[@class='card']//h3")

MODAL_WINDOW = ("xpath", "//h1/parent::div/parent::form")
MODAL_TITLE = ("xpath", "//form/div/h1")

