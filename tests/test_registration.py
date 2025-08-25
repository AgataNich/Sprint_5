import pytest
from locators import Locators
from curl import *
from data import Credential
from helper import *


class TestCheckRegistration:
    # Успешная регистрация
    def test_new_registration (self, driver):
        driver.get(register_site)

        # Генерация уникального email и пароля
        email, password = generate_registration_data()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.field_name)).send_keys("Test User")
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.field_email)).send_keys(email)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.field_password)).send_keys(password)
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.button_login)).click()

        # Проверка успешного входа
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.button_entrance))
        assert driver.current_url == login_site

    # Ошибка "Такой пользователь уже существует" при повторной регистрации существующего аккаунта
    def test_creation_existing_account (self, driver):
        driver.get(register_site)

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.field_name)).send_keys(Credential.name)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.field_email)).send_keys(Credential.email)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.field_password)).send_keys(Credential.password)
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.button_login)).click()

        # Проверяем появление ошибки "аккаунт уже существует"
        error_element = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.inscription_error_account))
        assert error_element.is_displayed()

    # Ошибка "Некорректный пароль" при пароле меньше 6 символов
    @pytest.mark.parametrize("password", ["123", "12345"])
    def test_error_password(self, driver, password):
        driver.get(register_site)

        email = faker.email()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.field_name)).send_keys("Test User")
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.field_email)).send_keys(email)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.field_password)).send_keys(password)
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.button_login)).click()

        # Проверяем появление ошибки "Некорректный пароль"
        error_element = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.inscription_error_password))
        assert error_element.is_displayed()

    # Проверка обязательных полей: имя, email, пароль
    @pytest.mark.parametrize("field_locator",
                             [Locators.field_name, Locators.field_email, Locators.field_password])
    def test_registration_required_fields(self, driver, field_locator):
        driver.get(register_site)
        finder = driver.find_element

        # Заполняем поля
        finder(*Locators.field_name).send_keys(Credential.name)
        finder(*Locators.field_email).send_keys(Credential.email)
        finder(*Locators.field_password).send_keys(Credential.password)

        # Очищаем обязательное поле
        finder(*field_locator).clear()

        # Проверяем, что регистрация не прошла
        finder(*Locators.button_login).click()
        assert driver.current_url == register_site

