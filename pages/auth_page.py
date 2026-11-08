import allure

from pages.base_page import BasePage
from pages.inventory_page import InventoryPage
from test_data.users import Users


class AuthPage(BasePage):

    @property
    def username_field(self):
        return self.css("#user-name")

    @property
    def password_field(self):
        return self.css("#password")

    @property
    def login_btn(self):
        return self.css("#login-button")

    @allure.step("Открыть страницу авторизации")
    def open_page(self):
        self.open()
        return self

    @allure.step("Авторизация в 'saucedemo' пользователем {data_login}")
    def auth(self, data_login: Users):
        user = data_login.username
        password = data_login.password
        self.open_page()
        self.username_field.send_keys(user)
        assert self.username_field.get_attribute("value") == user, \
            f"Поле логина не соответствует: \n Expected: {user} \n Actual: {self.username_field.get_attribute('value')}"
        self.password_field.send_keys(password)
        assert self.password_field.get_attribute("value") == password, \
            f"Поле пароля не соответствует: \n Expected: {password} \n Actual: {self.password_field.get_attribute('value')}"
        self.login_btn.click()
        return InventoryPage(self.driver).check_open_page()
