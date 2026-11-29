from enum import Enum


class ErrorsLogin(Enum):

    n_valid = "Epic sadface: Username and password do not match any user in this service"
    empty_fild = "Epic sadface: Username is required"

    def __init__(self, fail_login):
        self.fail_login = fail_login