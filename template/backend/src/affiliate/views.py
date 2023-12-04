from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.contrib.auth.decorators import permission_required
from django.conf import settings

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from app_utils.id import generate_id
from app_utils.query_request import filter_by_parts

from affiliate.serializers import AffiliateSerializer

from affiliate.validations.affiliate import validate_affiliate

from partner.models import partner
from affiliate.models import affiliate

import logging
logging = logging.getLogger(__name__)

class AffiliateList(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get list of affiliates
        """
        try:
            # Get a list of affiliates
            # * If requester belong to admin (belong_admin_unit) then get all affiliates,
            # * otherwise get only affiliates that requester belong to
            if request.user.belong_admin_unit:
                affiliates = affiliate.objects.all()
            else:
                affiliates = [request.user.affiliate]
            # Serialize and filter affiliates
            affiliates = AffiliateSerializer(affiliates, many=True)
            affiliate_id = request.query_params.get('affiliate_id', None)
            fields = ['name', 'location']
            affiliates = filter_by_parts(affiliates.data, request, fields)
            affiliates = list(filter(lambda aff: aff['id'] == int(affiliate_id), affiliates)) if affiliate_id else affiliates
            logging.info(f"user '{request.user}' was searching affiliate list and return {len(affiliates)} rows.")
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
    @method_decorator(permission_required('authentication.custom_view_affiliate', raise_exception=True))
    def get(self, request):
        """
        Get affiliate info
        """
        try:
            affiliate_id = request.query_params.get('affiliate_id')
            affiliate_obj = affiliate.objects.get(id=affiliate_id)
            affiliate_info = AffiliateSerializer(affiliate_obj).data
            return JsonResponse(affiliate_info, status=status.HTTP_200_OK)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting affiliate',
                'error_i18n': 'error.getAffiliate'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @method_decorator(csrf_protect)
    @method_decorator(permission_required('authentication.create_affiliate', raise_exception=True))
    def post(self, request):
        """
        Create new affiliate(s)
        """
        try:
            new_affiliates = request.data.get('affiliates')

            # TODO: Getting affiliate config (max_site_admin, max_doctor, max_nurse)
            max_site_admin = 5
            max_doctor = 5
            max_nurse = 10

            partner_obj = partner.objects.get(id=settings.PARTNER_ID)

            for afl in new_affiliates:
                affiliate.objects.create(
                    id=generate_id(partner_obj.domain_slug.upper(), affiliate),
                    name=afl['name'],
                    location=afl['location'],
                    type=afl['type'],
                    primary_email=afl['primary_email'],
                    max_site_admin=max_site_admin,
                    max_doctor=max_doctor,
                    max_nurse=max_nurse,
                    is_active=afl['is_active'],
                    partner=partner_obj
                )
            logging.info(f"user '{request.user}' was creating {len(new_affiliates)} new affiliate(s).")
            return JsonResponse({
                'new_aff_length': len(new_affiliates)
            })
        
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while creating new affliate(s)',
                'error_i18n': 'error.createAffliate'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    @method_decorator(csrf_protect)
    @method_decorator(permission_required('authentication.edit_affiliate', raise_exception=True))
    def put(self, request):
        """
        Update affiliate info
        """
        try:
            # Validate incoming data
            data = {
                'id': request.data.get('id'),
                'name': request.data.get('name'),
                'location': request.data.get('location') or None,
                'type': request.data.get('type'),
                'primary_email': request.data.get('primary_email'),
                'is_active': request.data.get('is_active')
            }
            validate_affiliate(data)

            # Update affiliate info
            affiliate_obj = affiliate.objects.get(id=data['id'])
            affiliate_obj.name = data['name']
            affiliate_obj.location = data['location']
            affiliate_obj.type = data['type']
            affiliate_obj.primary_email = data['primary_email']
            affiliate_obj.is_active = data['is_active']
            affiliate_obj.save()
            logging.info(f"user '{request.user}' was editing affiliate (id: {data['id']}) info .")
            return JsonResponse({'message': 'แก้ไขข้อมูลเรียบร้อยแล้ว'}, status=status.HTTP_200_OK)
        
        except ValueError as e:
            logging.error(f'Invalid account info to update: {str(e)}')
            return JsonResponse({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
        except affiliate.DoesNotExist:
            logging.error('Affiliate not found')
            return JsonResponse({
                'error': 'Affiliate not found',
                'error_i18n': 'error.affliateNotFound'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            logging.error(f'Cannot update account info: {str(e)}')
            return JsonResponse({
                'error': 'Error occured while editing affliate.',
                'error_i18n': 'error.editAffliate'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)