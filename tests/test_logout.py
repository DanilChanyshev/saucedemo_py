import allure

from test_data.users import Users


class Test_logout_users:

    @allure.epic("SauceDemo")
    @allure.feature("Авторизация")
    @allure.title("Выход из под авторизованного пользователя")
    @allure.story("Выход из под авторизованного пользователя")
    @allure.tag("UI")
    def test_logout(self, setup_driver, auth_page):
            (
                auth_page
                    .auth(Users.standard_user)
                    .logout_account()
            )
