from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import JSONParser
from django.conf import settings

class WebhookView(APIView):
    parser_classes = [JSONParser]
    
    def post(self, request):
        api_key = request.META.get('HTTP_X_WEBHOOK_API_KEY')
        if api_key != settings.WEBHOOK_AUTHEN_KEY:
            return Response({'detail': 'Authentication failed'}, status=status.HTTP_401_UNAUTHORIZED)
        else:
            data = request.data
            print(data)
            return Response({'detail': 'Webhook received and processed'}, status=status.HTTP_200_OK)