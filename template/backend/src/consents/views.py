from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect

from rest_framework.views import APIView
from rest_framework.response import Response


from django_redis import get_redis_connection

import json

from authentication.utils import generate_token_from_uid

class ConsentRequest(APIView):

    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Handle consent request from nurse and send a link to customer.
        """
        # TODO: Check if customer has not already consented
        # TODO: Send consent request to customer
        destination = request.data.get('destination')
        channel = request.data.get('channel')
        # Create token for nurse
        # token = generate_token_from_uid(request.user.id)
        token = generate_token_from_uid(1) # TODO: Remove this line
        return JsonResponse({'token': token})
    
class ConsentResponse(APIView):

    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Handle customer response to consent and notify to nurse.
        """
        token = request.data.get('token')
        connection = get_redis_connection('default')
        data = json.dumps({'id': 1, 'token': token}) # TODO: Replace hardcode id
        connection.publish('notify_consent_responsed', data)
        connection.close()
        return Response('OK')