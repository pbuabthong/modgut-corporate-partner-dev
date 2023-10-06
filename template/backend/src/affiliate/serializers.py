from rest_framework import serializers
from affiliate.models import affiliate
class AffiliateSerializer(serializers.ModelSerializer):
    email = serializers.SerializerMethodField()
    status = serializers.SerializerMethodField()
    class Meta:
        model = affiliate
        fields = ['id', 'name', 'location', 'type', 'email', 'status']
    
    def get_email(self, obj):
        return obj.primary_email
    
    def get_status(self, obj):
        return 'active' if obj.is_active else 'inactive'
