import logging

from django.shortcuts import redirect
from django.http import JsonResponse, Http404
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from tiny_url.models import Urls
from rest_framework.views import APIView, status

# Create your views here.
class Redirect(APIView):

    # @method_decorator(csrf_protect)
    def get(self, request, key): 

        try:
            
            url = Urls.objects.filter(key=key).first()

            # check has key and is_active is True
            if url and url.is_active == True:
                url.clicks = url.clicks + 1
                url.save()
                
                return redirect(str(url.target_url))

        except Http404:
            logging.error(f"cannot find key: {key}")
            return JsonResponse(
                {
                    "error": "Cannot find customer with provided id",
                    "error_i18n": "customerNotFound",
                },
                status=status.HTTP_404_NOT_FOUND,
            )
