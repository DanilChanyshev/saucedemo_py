import allure
import pytest

from test_data.login_failed import ErrorsLogin
from test_data.users import Users


class Test_auth_users:

    @pytest.mark.parametrize("user", [
        Users.standard_user,
        Users.failed_user,
        Users.failde_login,
        Users.failde_pass,
        Users.empty_data
    ])

    @allure.epic("SauceDemo")
    @allure.feature("Авторизация")
    @allure.title("Авторизация с невалидными данными")
    @allure.story("Авторизация с невалидными данными")
    @allure.tag("UI")
    def test_auth(self, setup_driver, auth_page, user):

        if user == Users.standard_user:
            (
                auth_page
                .auth(user)
            )
        elif user == Users.empty_data:
            (
                auth_page
                .auth_fail(user, ErrorsLogin.empty_fild)
            )
        else:
            (
                auth_page
                .auth_fail(user, ErrorsLogin.n_valid)
            )
