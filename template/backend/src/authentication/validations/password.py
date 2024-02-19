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


def validate_changing_password(user, old_pwd, new_pwd, confirm_pwd):
    """
    Validate changing password
    @params     user            User        user object
    @params     old_pwd         string      old password
    @params     new_pwd         string      new password
    @params     confirm_pwd     string      confirm password
    @return                     boolean     True if valid, otherwise raise `ValueError`
    """

    # 1: Check if old password is correct
    if not user.check_password(old_pwd):
        raise ValueError("Old password is incorrect")

    # 2: Check if new password is the same as old password
    if old_pwd == new_pwd:
        raise ValueError("New password is the same as old password")

    # 3: Check if new password is the same as confirm password
    if new_pwd != confirm_pwd:
        raise ValueError("New password is not the same as confirm password")

    # 4: Check if new password is valid
    try:
        validate_password(new_pwd)
    except ValueError as e:
        raise e

    # Otherwise, return True
    return True
