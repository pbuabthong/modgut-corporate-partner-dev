from django.contrib.auth import get_user_model

from rest_framework.decorators import api_view
from rest_framework.response import Response

from sesame.utils import get_token

@api_view(['GET'])
def get_token_by_uid(request):
    """
    This view is used to generate a token for a user.
    """
    # Get user from user id
    uid = request.GET.get('uid')
    # TODO: uid = request.user.id
    User = get_user_model()
    user = User.objects.get(id=uid)
    token = get_token(user)
    return Response(token)