import allure

from test_data.inventory_items import ItemsInventory
from test_data.users import Users


class TestCreateOrder():

    @allure.epic("SauceDemo")
    @allure.feature("Создание полного заказа")
    @allure.title("Создание полного заказа")
    @allure.story("Создание полного заказа")
    @allure.tag("UI")
    def test_create_order(self, setup_driver, auth_page):
        (
            auth_page
            .auth(Users.standard_user)
            .click_add_to_cart("Sauce Labs Bolt T-Shirt")
            .move_shopping_cart()
            .check_cart_items(1)
            .check_first_product()
            .click_checkout()
            .fill_users_data("Danil", "Slowbroo", "1111")
            .click_continue()
            .check_inventory_item([ItemsInventory.bolt_t_shirt])
            .click_finish()
            .check_complete_header()
            .back_inventory_page()
        )
