from rest_framework import serializers

from mykits.models import lab_test
from affiliate.models import affiliate

from user_account.serializers import UserAccountSerializer
from affiliate.serializers import AffiliateSerializer

class TestKitSerializer(serializers.ModelSerializer):
    affiliate = serializers.SerializerMethodField()
    customer = serializers.SerializerMethodField()
    status = serializers.CharField(source='get_status_display')

    class Meta:
        model = lab_test
        fields = ['lab_number', 'status', 'hash_code', 'register_date', 'affiliate', 'customer']

    def get_affiliate(self, obj):
        try:
            affiliate_obj = affiliate.objects.get(id=obj.affiliate_id)
            return AffiliateSerializer(affiliate_obj).data
        except affiliate.DoesNotExist:
            return None
        
    def get_customer(self, obj):
        return UserAccountSerializer(obj.custom_user.user_id).data
        
