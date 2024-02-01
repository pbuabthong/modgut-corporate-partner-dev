from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework import serializers

from account.models import user_display_role

from .utils import SYSTEM_ROLES_PRIORITY, format_roles_object

User = get_user_model()

class AccountSerializer(serializers.ModelSerializer):
    roles = serializers.SerializerMethodField()
    affiliate = serializers.SerializerMethodField()
    contact_channel = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'middle_name', 'roles', 'affiliate', 'contact_channel', 'email', 'inter_call_code', 'account_mobile', 'is_active']
    
    def get_roles(self, obj):
        roles = user_display_role.objects.filter(user=obj)
        # Format to list of (display_role, system_role)
        roles = roles.values_list('display_role__name', 'display_role__role__name')
        roles = format_roles_object(roles)
        # Sort by system role priority
        roles = sorted(roles, key=lambda x: SYSTEM_ROLES_PRIORITY.index(x['system_role']))
        return roles
    
    def get_affiliate(self, obj):
        if not obj.affiliate:
           return None
        location = obj.affiliate.location
        affiliate = {
          'id': obj.affiliate.id,
          # TODO: Update when affiliate has name_th, name_en
          'name_th': obj.affiliate.name,
          'name_en': f'[EN] {obj.affiliate.name}',
          'location': location,
          'display': f"{obj.affiliate.name} {f'({location})' if location else ''}".rstrip()
        }
        return affiliate
    
    def get_contact_channel(self, obj):
        if obj.email:
          return 'email'
        if obj.account_mobile:
          return 'account_mobile'
        