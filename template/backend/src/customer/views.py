from affiliate.models import affiliate, affiliate_customer
from rest_framework.views import APIView
from django.http import JsonResponse
from django.core.serializers.json import DjangoJSONEncoder
import json
from django.conf import settings
from customer.utils import group_by_partner_id
from customer.models import register_with_partner
from partner.models import partner
from affiliate.serializers import AffiliateSerializer
from account.models import User

class ActivePermission(APIView):
    def get(self, request):
        try:
            customer_id = request.query_params.get("user_id")

            # Get the list of affiliate IDs for the given customer
            customer_affiliates = affiliate_customer.objects.filter(
                customer_id=customer_id
            ).order_by('created_at').values_list('affiliate_id', flat=True)

            # Get the affiliate objects for the customer's affiliates
            affiliates = affiliate.objects.filter(id__in=customer_affiliates)
            registered_partners = group_by_partner_id(list(affiliates.values()))

            if len(registered_partners) > 0: # เคยลงทะเบียนกับ modgut แล้ว
                is_need_perm = not any(partner['partner_id'] == request.user.partner.id for partner in registered_partners)
                if is_need_perm: # ไม่มี requester partner ใน list ที่เคย regis
                    # เช็คว่าเคยให้ perm หรือยัง
                    partner_obj = partner.objects.get(id=request.user.partner.id)
                    registration = register_with_partner.objects.filter(user=customer_id, partner=partner_obj).exists()

                    if registration:
                        return JsonResponse({"is_permission": True})
                    else:
                        # affiliate_obj = request.user.affiliate
                        # affiliate_data = AffiliateSerializer(affiliate_obj).data
                        # return JsonResponse(affiliate_data)
                        return JsonResponse({"is_permission": False})
                else:
                    return JsonResponse({"is_permission": True})
            else:
                return JsonResponse({"is_permission": True})

            # Serialize the affiliate objects
            # serialized_data = json.dumps(registered_partners, cls=DjangoJSONEncoder)
            # return JsonResponse(serialized_data, safe=False)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
        
class PermissionRequest(APIView):
    def post(self, request):
        try:
            customer_id = int(request.data.get("customer_id"))
            permission_method = int(request.data.get("permission_method"))
            permission_destination = request.data.get("permission_destination")

            # Get partner object
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)

            # Get staff object
            staff_obj = User.objects.get(id=request.user.id, partner=settings.PARTNER_ID)

            # Save consent data to the database
            try:
                permission_obj = register_with_partner()
                permission_obj.user = customer_id
                permission_obj.partner = partner_obj
                permission_obj.permission_method = permission_method
                permission_obj.permission_destination = permission_destination
                permission_obj.permission_requester = staff_obj
                permission_obj.save()
                return JsonResponse({"message": True})
            except Exception as error:
                return JsonResponse(
                    {
                        "info": str(error),
                    },
                )
        except Exception as error:
            return JsonResponse(
                {
                    "info": str(error),
                    },
                )
