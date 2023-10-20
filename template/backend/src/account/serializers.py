from rest_framework import serializers
from django.contrib.auth import get_user_model
from account.models import display_role
from partner.models import partner
from django.conf import settings
User = get_user_model()

class AccountSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()
    affiliate = serializers.SerializerMethodField()
    contact_channel = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'middle_name', 'role', 'affiliate', 'contact_channel', 'email', 'inter_call_code', 'account_mobile']
    
    def get_role(self, obj):
        partner_obj = partner.objects.get(id=int(settings.PARTNER_ID))
        try:
          display_role_obj = display_role.objects.get(partner=partner_obj, role=obj.role)
          return {'display_role': str(display_role_obj.name), 'system_role': str(obj.role)}
        except display_role.DoesNotExist:
          return {'display_role': '', 'system_role': str(obj.role)}
    
    def get_affiliate(self, obj):
        affiliate = {
          'name': obj.affiliate.name,
          'location': obj.affiliate.location,
        }
        return affiliate
    
    def get_contact_channel(self, obj):
        if obj.email:
          return 'email'
        if obj.account_mobile:
          return 'account_mobile'
