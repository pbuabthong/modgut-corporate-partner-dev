from rest_framework import serializers
from django.contrib.auth import get_user_model
User = get_user_model()

class AccountSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()
    affiliate = serializers.SerializerMethodField()
    contact_channel = serializers.SerializerMethodField()
    mobile = serializers.SerializerMethodField()
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'middle_name', 'role', 'affiliate', 'contact_channel', 'email', 'mobile']
    def get_role(self, obj):
        return str(obj.role)
    def get_affiliate(self, obj):
        affiliate = {
          'name':obj.affiliate.name,
          'location':obj.affiliate.location,
        }
        return affiliate
    def get_contact_channel(self, obj):
        if obj.email:
          return 'email'
        if obj.phone:
          return 'phone'
    def get_mobile(self, obj):
        return obj.phone
