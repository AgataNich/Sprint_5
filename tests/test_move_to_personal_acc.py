import pytest
from curl import *
from locators import Locators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class TestMoveToPersonalAcc:
    # Проверка перехода по клику на "Личный кабинет"
    def test_check_transition_by_personal_acc(self, driver, start_from_main_page):
        driver = start_from_main_page

        driver.find_element(*Locators.button_personal_area).click()

        # Проверка успешного перехода в Личный кабинет
        WebDriverWait(driver, 5).until(EC.presence_of_element_located(Locators.inscription_profile))
        assert driver.current_url == profile_site

    # Проверка перехода в Конструктор через конопку "Конструктор" и через клик на Лого
    @pytest.mark.parametrize("click_locator", [
        Locators.button_constaction, Locators.logo,])
    def test_check_transition_in_constructor(self, driver, click_locator, start_from_main_page):
        driver = start_from_main_page

        driver.find_element(*Locators.button_personal_area).click()
        driver.find_element(*click_locator).click()

        # Проверка успешного перехода в Конструктор
        WebDriverWait(driver, 5).until(EC.presence_of_element_located(Locators.active_section))
        assert driver.current_url == main_site

    # Проверка выхода по кнопке «Выйти» в личном кабинете
    def test_logout_from_personal_acc(self, driver, start_from_main_page):
        driver = start_from_main_page

        driver.find_element(*Locators.button_personal_area).click()
        logout_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.button_exit))

        # Скроллим к кнопке и кликаем
        driver.execute_script("arguments[0].scrollIntoView(true);", logout_button)
        driver.execute_script("arguments[0].click();", logout_button)

        # Проверка успешного выхода
        WebDriverWait(driver, 5).until(EC.presence_of_element_located(Locators.button_entrance))
        assert driver.current_url == login_site

