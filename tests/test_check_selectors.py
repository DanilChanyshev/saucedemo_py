import allure

from test_data.users import Users


class TestCheckSelectors():

    @allure.epic("SauceDemo")
    @allure.feature("Построение селекторов")
    @allure.title("Построение селекторов")
    @allure.story("Добавление товара в корзину")
    @allure.tag("UI")
    def test_check_selectors(self, setup_driver, auth_page):
        (
            auth_page
            .auth(Users.standard_user)
            .check_base_locator()
            .check_css_selector()
            .check_xpath_selector()
        )
