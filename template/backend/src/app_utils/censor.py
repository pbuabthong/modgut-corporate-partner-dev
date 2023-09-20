MAX_CENSOR_LENGTH = 10

def censor_string(text, shown_count=3, shown_tail=False):
    if not text or len(str(text)) <= shown_count:
        return text
    text = str(text)
    censor_length = len(text) - shown_count
    censor_length = censor_length if censor_length <= MAX_CENSOR_LENGTH else MAX_CENSOR_LENGTH
    if shown_tail:
        return '*' * censor_length + text[-shown_count:]
    else:
        return text[:shown_count] + '*' * censor_length
    
def censor_email(email):
    if not email:
        return email
    email = email.split('@')
    if len(email) != 2:
        return email
    return f'{censor_string(email[0])}@{email[1]}'