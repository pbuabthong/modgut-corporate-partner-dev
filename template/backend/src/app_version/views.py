from rest_framework.views import APIView
from django.http import JsonResponse
from rest_framework import status
import logging

logging = logging.getLogger(__name__)

class AppVersion(APIView):

    def get(self, request):
        """
        Get App Version from version.txt
        """
        try:
            # read version from file
            with open("app_version/version.txt", "r") as f:
                version = f.read().strip()
            return JsonResponse({"version": version}, status=status.HTTP_200_OK)

        except Exception as e:
            logging.error(f"Cannot read version from version.txt: {e}")
            return JsonResponse(
                {
                    "version": "0.0.0"
                },
                status=status.HTTP_200_OK,
            )
