from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

from django_redis import get_redis_connection

import json

@api_view(['POST'])
def response_to_consent(request):
    """
    Handle customer response to consent and notify to nurse.
    """
    token = request.data.get('token')
    connection = get_redis_connection('default')
    data = json.dumps({'id': 1, 'status': 'accepted', 'token': token})
    connection.publish('notify_consent_responsed', data)
    return Response('OK')