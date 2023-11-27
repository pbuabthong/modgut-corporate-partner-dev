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
        fields = ['id', 'first_name', 'last_name', 'middle_name', 'role', 'affiliate', 'contact_channel', 'email', 'inter_call_code', 'account_mobile', 'is_active']
    
    def get_role(self, obj):
        account = User.objects.get(id=obj.id)
        if account.display_role:
            return {'display_role': account.display_role.name, 'system_role': account.role.name}
        return {'display_role': '', 'system_role': account.role.name}
    
    def get_affiliate(self, obj):
        if not obj.affiliate:
           return None
        location = obj.affiliate.location
        affiliate = {
          'id': obj.affiliate.id,
          'name': obj.affiliate.name,
          'location': location,
          'display': f"{obj.affiliate.name} {f'({location})' if location else ''}".rstrip()
        }
        return affiliate
    
    def get_contact_channel(self, obj):
        if obj.email:
          return 'email'
        if obj.account_mobile:
          return 'account_mobile'
