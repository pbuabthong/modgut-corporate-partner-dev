from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.conf import settings

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from app_utils.query_request import filter_by_parts

from affiliate.serializers import AffiliateSerializer

from affiliate.validations.affiliate import validate_affiliate

from partner.models import partner
from affiliate.models import affiliate

import logging

class AffiliateList(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        try:
            affiliates = affiliate.objects.all()
            affiliates = AffiliateSerializer(affiliates, many=True)
            fields = ['name', 'location']
            affiliates = filter_by_parts(affiliates.data, request, fields)
            return JsonResponse(affiliates, safe=False)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting list of affiliates',
                'error_i18n': 'error.getAffiliateList'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class Affiliate(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get affiliate info
        """
        try:
            aff_id = request.query_params.get('aff_id')
            affiliate_obj = affiliate.objects.get(id=aff_id)
            return JsonResponse({
                'id': aff_id,
                'name': affiliate_obj.name,
                'location': affiliate_obj.location,
                'type': affiliate_obj.type,
                'email': affiliate_obj.primary_email,
                'status': affiliate_obj.is_active
            }, status=status.HTTP_200_OK)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting affiliate',
                'error_i18n': 'error.getAffiliate'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Create new affiliate(s)
        """
        # TODO: Fix this function (using body instead of query parameters)
        try:
            query_parameters = request.GET
            # Iterate through the query parameters and collect values
            new_aff_list = []
            for key, value in query_parameters.items():
                if key.startswith('newAffiliatesList[') and key.endswith('][id]'):
                    # Extract the 'id' value from the query parameter
                    id = value
                    name_key = key.replace('][id]', '][name]')
                    location_key = key.replace('][id]', '][location]')
                    type_key = key.replace('][id]', '][type]')
                    email_key = key.replace('][id]', '][email]')
                    status_key = key.replace('][id]', '][status]')

                    name_value = query_parameters.get(name_key)
                    location_value = query_parameters.get(location_key)
                    type_value = query_parameters.get(type_key)
                    email_value = query_parameters.get(email_key)
                    status_value = query_parameters.get(status_key)

                    new_aff_list.append({
                        'name': name_value,
                        'location': location_value,
                        'type': type_value,
                        'email': email_value,
                        'status': status_value,
                    })
            for aff in new_aff_list:
                affiliate.objects.create(name=aff['name'], location=aff['location'], type=aff['type'],
                                        #TODO:  Replace 0 with default value that user define at system 1 (portal)
                                    primary_email=aff['email'], max_site_admin=0, max_doctor=0, max_nurse=0,
                                    is_active=aff['status']== 'active',
                                    partner=partner.objects.get(id=settings.PARTNER_ID))
            return JsonResponse({
                'new_aff_length':len(new_aff_list)
            })
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while creating new affliate(s)',
                'error_i18n': 'error.createAffliate'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    @method_decorator(csrf_protect)
    def put(self, request):
        """
        Update affiliate info
        """
        # TODO: Fix this function (using body instead of query parameters)
        # Get data
        try:
            aff_id = request.query_params.get('aff_id')
            affiliate_obj = affiliate.objects.get(id=aff_id)
            name = request.query_params.get('name')
            location = request.query_params.get('location')
            aff_type = request.query_params.get('type')
            email = request.query_params.get('email')
            aff_status = request.query_params.get('status')
            update_col = {
                'aff_id': aff_id,
                'name': name,
                'location': location,
                'type': aff_type,
                'email': email,
                'status': aff_status,
            }
            validate_affiliate(update_col)
            affiliate_obj.name = name
            affiliate_obj.location = location
            affiliate_obj.type = aff_type
            affiliate_obj.primary_email = email
            affiliate_obj.is_active = aff_status == 'active'
            affiliate_obj.save()
            return JsonResponse({'message': 'แก้ไขข้อมูลเรียบร้อยแล้ว'}, status=status.HTTP_200_OK)
        except ValueError as e:
            logging.error(f'Invalid account info to update: {str(e)}')
            return JsonResponse({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            logging.error(f'Cannot update account info: {str(e)}')
            return JsonResponse({'error': 'Error occured while editing affliate.',
                'error_i18n': 'error.editAffliate'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)