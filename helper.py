from faker import Faker
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException

faker = Faker()

def generate_registration_data():
    email = faker.email()
    password = faker.password(length=12, special_chars=True, digits=True, upper_case=True, lower_case=True)
    return email, password

def safe_click(driver, locator, timeout=10):
    try:
        # Ждём, пока элемент станет кликабельным
        element = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
        element.click()
    except (ElementClickInterceptedException, TimeoutException):
        # Если не вышло — пробуем JS-клик
        element = WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))
        driver.execute_script("arguments[0].click();", element)
