import allure

from pages.base_page import BasePage


class ContainerPage(BasePage):

    @property
    def burger_btn(self):
        return self.css("#react-burger-menu-btn")
    @property
    def logout_sidebar(self):
        return self.css("#logout_sidebar_link")

    @allure.step("Выйти из аккаунта")
    def logout_account(self):
        from pages.auth_page import AuthPage
        self.burger_btn.click()
        self.logout_sidebar.click()
        return AuthPage(self.driver).check_open_page
