import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helper import safe_click


class TestCheckSections:

    @pytest.mark.parametrize(
        "click_locator, expected_text",
        [
            (Locators.inscription_bread, "Булки"),
            (Locators.inscription_sause, "Соусы"),
            (Locators.inscription_fillings, "Начинки"),
        ],
    )
    def test_check_sections(self, start_from_login_page, click_locator, expected_text):
        driver = start_from_login_page

        # Клик по вкладке
        safe_click(driver, click_locator)

        # Проверка, что раздел открылся
        new_element = WebDriverWait(driver, 10).until(EC.presence_of_element_located(Locators.active_section))
        assert new_element.is_displayed()

        # Проверка текста вкладки
        active_tab = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.active_section))
        assert expected_text in active_tab.text

