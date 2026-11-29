from enum import Enum


class Users(Enum):
    standard_user = "standard_user", "secret_sauce"
    locked_out_user = "locked_out_user", "secret_sauce"
    problem_user = "problem_user", "secret_sauce"
    performance_glitch_user = "performance_glitch_user", "secret_sauce"
    error_user = "error_user", "secret_sauce"
    visual_user = "visual_user", "secret_sauce"

    def __init__(self, username, password):
        self.username = username
        self.password = password
