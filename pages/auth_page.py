import allure

from pages.base_page import BasePage
from pages.inventory_page import InventoryPage
from test_data.login_failed import ErrorsLogin
from test_data.users import Users


class AuthPage(BasePage):

    @property
    def login_container(self):
        return self.css(".login_container")
    @property
    def username_field(self):
        return self.css("#user-name")
    @property
    def password_field(self):
        return self.css("#password")
    @property
    def login_btn(self):
        return self.css("#login-button")
    @property
    def error_modal(self):
        return self.css(".error-message-container")

    @allure.step("Открыть страницу авторизации")
    def open_page(self):
        self.open()
        return self

    @allure.step("проверить открытие страницы")
    def check_open_page(self):
        assert self.login_container.is_displayed()
        return self

    @allure.step("Авторизация в 'saucedemo' пользователем {data_login}")
    def auth(self, data_login: Users):
        self.__fill_login_form(data_login)
        self.login_btn.click()
        return InventoryPage(self.driver).check_open_page()

    @allure.step("Авторизация в 'saucedemo' пользователем {data_login}")
    def auth_fail(self, data_login: Users, error: ErrorsLogin):
        self.__fill_login_form(data_login)
        self.login_btn.click()
        assert self.error_modal.is_displayed()
        assert error.value == self.error_modal.text
        return self

    def __fill_login_form(self, data_login: Users):
        user = data_login.username
        password = data_login.password
        self.open_page()
        self.username_field.send_keys(user)
        assert self.username_field.get_attribute("value") == user, \
            f"Поле логина не соответствует: \n Expected: {user} \n Actual: {self.username_field.get_attribute('value')}"
        self.password_field.send_keys(password)
        assert self.password_field.get_attribute("value") == password, \
            f"Поле пароля не соответствует: \n Expected: {password} \n Actual: {self.password_field.get_attribute('value')}"
