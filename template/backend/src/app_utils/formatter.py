def format_fullname(first, middle, last):
    """
    Format fullname from first, middle, and last name
    """
    if middle:
        return f'{first} {middle} {last}'
    else:
        return f'{first} {last}'