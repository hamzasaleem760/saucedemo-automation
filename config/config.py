BASE_URL = "https://www.saucedemo.com"

DEFAULT_TIMEOUT = 10  # seconds, used for explicit waits

USERS = {
    "standard": {"username": "standard_user", "password": "secret_sauce"},
    "locked_out": {"username": "locked_out_user", "password": "secret_sauce"},
    "problem": {"username": "problem_user", "password": "secret_sauce"},
    "performance_glitch": {"username": "performance_glitch_user", "password": "secret_sauce"},
}

INVALID_PASSWORD = "wrong_password"
