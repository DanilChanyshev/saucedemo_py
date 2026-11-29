import allure

from test_data.users import Users


class TestCart:

    @allure.parent_suite("SauceDemo")
    @allure.suite("Корзина")
    @allure.epic("SauceDemo")
    @allure.feature("Добавление товара в корзину")
    @allure.title("Добавление товара в корзину")
    @allure.description("Авторизация. Добавление товара. Проверка добавленного товара в корзину")
    @allure.story("Добавление товара в корзину")
    @allure.tag("UI")
    def test_cart(self, setup_driver, auth_page):
        (
            auth_page
            .auth(Users.standard_user)
            .click_add_to_cart("Sauce Labs Bolt T-Shirt")
            .move_shopping_cart()
            .check_cart_items(1)
            .check_first_product()
        )
