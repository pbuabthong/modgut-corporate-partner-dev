from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework import serializers

from account.models import user_display_role

from .utils import SYSTEM_ROLES_PRIORITY

User = get_user_model()

class AccountSerializer(serializers.ModelSerializer):
    roles = serializers.SerializerMethodField()
    affiliate = serializers.SerializerMethodField()
    contact_channel = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'middle_name', 'roles', 'affiliate', 'contact_channel', 'email', 'inter_call_code', 'account_mobile', 'is_active']
    
    def get_roles(self, obj):
        user_display_roles = user_display_role.objects.filter(user=obj)
        # Format to list of (display_role, system_role)
        user_display_roles = user_display_roles.values_list('display_role__name', 'display_role__role__name')
        # Sort by system role priority
        user_display_roles = sorted(user_display_roles, key=lambda x: SYSTEM_ROLES_PRIORITY.index(x[1]))
        return {
            'display_roles': list(map(lambda x: x[0], user_display_roles)),
            'system_roles': list(map(lambda x: x[1], user_display_roles))
        }
    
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
