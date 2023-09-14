from django.contrib.auth import get_user_model
from sesame.utils import get_token

def generate_token_from_uid(uid):
    User = get_user_model()
    user = User.objects.get(id=uid)
    return get_token(user)