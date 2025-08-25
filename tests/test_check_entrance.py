import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from data import Credential
from curl import *

class TestCheckLoginVariants:
    @pytest.mark.parametrize(
        "url, open_login_button",
        [
            (main_site, Locators.entrance_on_the_main),  # большая кнопка "Войти в аккаунт" на главной
            (main_site, Locators.button_personal_area),            # через личный кабинет
            (register_site, Locators.inscription_button_entrance),     # кнопка в форме регистрации
            (forgot_password_site, Locators.inscription_button_entrance), # кнопка в форме восстановления пароля
        ]
    )
    def test_check_login_variants(self, driver, url, open_login_button):

        # Проверка входа разными способами:
        # 1. 'Войти в аккаунт' на главной
        # 2. 'Личный кабинет'
        # 3. Через форму регистрации
        # 4. Через форму восстановления пароля

        driver.get(url)
        finder = driver.find_element
        # Переход к форме логина
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(open_login_button)).click()

        # Ввод данных
        finder(*Locators.field_email).send_keys(Credential.email)
        finder(*Locators.field_password).send_keys(Credential.password)
        finder(*Locators.button_entrance).click()

        # Проверка успешного входа
        WebDriverWait(driver, 5).until(EC.presence_of_element_located(Locators.button_arrange_order))
        assert driver.current_url == main_site

    # Проверка невозможности авотризации с неправильным логином или паролем
    @pytest.mark.parametrize("field_locator, valid_value, invalid_value",
    [
        (Locators.field_email, Credential.email, Credential.email + "1"),
        (Locators.field_password, Credential.password, Credential.password + "1"),
    ])
    def test_unable_login_wrong_field(self, driver, field_locator, valid_value, invalid_value):
        driver.get(login_site)
        finder = driver.find_element

        # Заполняем email и пароль корректными данными
        finder(*Locators.field_email).send_keys(Credential.email)
        finder(*Locators.field_password).send_keys(Credential.password)

        # Перезаписываем одно поле некорректным значением
        finder(*field_locator).clear()
        finder(*field_locator).send_keys(invalid_value)

        # Проверка, что авторизация не прошла
        finder(*Locators.button_entrance).click()
        assert driver.current_url == login_site