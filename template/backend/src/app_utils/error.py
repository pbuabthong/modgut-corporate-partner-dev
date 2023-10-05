class CustomError(Exception):
    pass

class SmsError(Exception):
    pass

class ContentSmsError(Exception):
    pass

class ValidationError(Exception):
    pass

def make_i18n_keyword(message):
    """
    Make i18n keyword from message (ex: 'Hello World' -> 'helloWorld')
    """
    capitalized_messages = list(map(lambda m: m.capitalize(), message.split(' ')))
    capitalized_messages[0] = capitalized_messages[0].lower()
    return f"error.{''.join(capitalized_messages)}"