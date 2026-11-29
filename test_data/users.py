from enum import Enum


class Users(Enum):

    ##Валидные данные
    standard_user = "standard_user", "secret_sauce"
    locked_out_user = "locked_out_user", "secret_sauce"
    problem_user = "problem_user", "secret_sauce"
    performance_glitch_user = "performance_glitch_user", "secret_sauce"
    error_user = "error_user", "secret_sauce"
    visual_user = "visual_user", "secret_sauce"

    ##Невалидные данные
    failed_user = "failed_user", "secret_fail"
    failde_login = "failde_login", "secret_sauce"
    failde_pass = "standard_user", "secret_fail"
    empty_data = "", ""

    def __init__(self, username, password):
        self.username = username
        self.password = password
