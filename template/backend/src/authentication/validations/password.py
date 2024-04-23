from app_utils.error import CustomErrorAsDict


def validate_password(password):
    """
    Validate password
        @params     password        string      password
        @return                     boolean     True if valid, False otherwise
    """

    # 1: Minimum length of password is 8
    if len(password) < 8:
        raise ValueError("Password should have at least 8 characters")

    # 2: Contain alphabets
    if not any(char.isalpha() for char in password):
        raise ValueError("Password should contain at least one alphabet")

    # 3: Contain numbers
    if not any(char.isdigit() for char in password):
        raise ValueError("Password should contain at least one number")

    # 4: Contain uppercase letters
    if not any(char.isupper() for char in password):
        raise ValueError("Password should contain at least one uppercase letter")

    # 5: Contain lowercase letters
    if not any(char.islower() for char in password):
        raise ValueError("Password should contain at least one lowercase letter")


def validate_changing_password(
    user, current_password, new_password, confirm_new_password
):
    """
    Validate changing password
    @params     user                    User        user object
    @params     current_password        string      old password
    @params     new_password            string      new password
    @params     confirm_new_password    string      confirm password
    @return                             boolean     True if valid, otherwise raise `ValueError`
    """

    # 1: Check if old password is correct for the user with usable password
    if user.has_usable_password() and not user.check_password(current_password):
        raise CustomErrorAsDict(
            {"error": "Old password is incorrect", "error_i18n": "incorrectOldPassword"}
        )

    # 2: Check if new password is the same as old password
    if current_password == new_password:
        raise CustomErrorAsDict(
            {
                "error": "New password is the same as old password",
                "error_i18n": "newPasswordSameAsOldPassword",
            }
        )

    # 3: Check if new password is the same as confirm password
    if new_password != confirm_new_password:
        raise CustomErrorAsDict(
            {
                "error": "New password is not the same as confirm password",
                "error_i18n": "newPasswordNotSameAsConfirmPassword",
            }
        )

    # 4: Check if new password is valid
    try:
        validate_password(new_password)
    except ValueError as e:
        raise e

    # Otherwise, return True
    return True
