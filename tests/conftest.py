import pytest

from pages.auth_page import AuthPage


@pytest.fixture()
def auth_page(setup_driver):
    return AuthPage(setup_driver)
