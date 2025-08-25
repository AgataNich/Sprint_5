import pytest
from selenium import webdriver
from curl import *
from locators import Locators
from data import Credential


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def start_from_login_page(driver):
    driver.get(login_site)
    finder = driver.find_element
    # Авторизация
    finder(*Locators.field_email).send_keys(Credential.email)
    finder(*Locators.field_password).send_keys(Credential.password)
    finder(*Locators.button_entrance).click()

    return driver

@pytest.fixture
def start_from_main_page(driver):
    driver.get(main_site)
    finder = driver.find_element

    # Клик "Личный кабинет"
    finder(*Locators.button_personal_area).click()

    # Клик по кнопке "Войти" в Личном кабинете
    finder(*Locators.button_entrance).click()

    # Авторизация
    finder(*Locators.field_email).send_keys(Credential.email)
    finder(*Locators.field_password).send_keys(Credential.password)
    finder(*Locators.button_entrance).click()

    return driver

