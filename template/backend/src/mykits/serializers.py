from rest_framework import serializers

from mykits.models import lab_test
from affiliate.models import affiliate
from test_order.models import test_order
from account.models import User

from test_order.serializers import TestOrderSerializer
from user_account.serializers import UserInfoSerializer
from affiliate.serializers import AffiliateSerializer
from account.serializers import AccountSerializer
from consents.serializers import ConsentSerializer

class TestKitSerializer(serializers.ModelSerializer):
    status = serializers.CharField(source='get_status_display')
    affiliate = serializers.SerializerMethodField()
    customer = serializers.SerializerMethodField()
    consent = serializers.SerializerMethodField()
    doctor_partner = serializers.SerializerMethodField()
    show_report2business_date = serializers.SerializerMethodField()

    class Meta:
        model = lab_test
        fields = ['lab_number', 'status', 'hash_code', 'affiliate', 'customer', 'test_package', 'doctor_partner', 'register_date', 'consent', 'show_report2business_date']

    def get_affiliate(self, obj):
        try:
            affiliate_obj = affiliate.objects.get(id=obj.affiliate_id)
            return AffiliateSerializer(affiliate_obj).data
        except affiliate.DoesNotExist:
            return None
        
    def get_customer(self, obj):
        return UserInfoSerializer(obj.custom_user.user_id).data
    
    def get_doctor_partner(self, obj):
        doctor_partner_obj = User.objects.get(id=obj.doctor_partner_id)
        return AccountSerializer(doctor_partner_obj).data

    def get_consent(self, obj):
        return ConsentSerializer(obj.consent).data
    
    def get_show_report2business_date(self, obj):
        test_order_obj = test_order.objects.filter(test_kit_code=obj.hash_code).first()
        return test_order_obj.show_report2business_date if test_order_obj else None
 
class TestKitRelatedInfoSerializer(serializers.ModelSerializer):
    lab_test = serializers.SerializerMethodField()
    test_order = serializers.SerializerMethodField()
    customer = serializers.SerializerMethodField()

    class Meta:
        model = lab_test
        fields = ['lab_test', 'test_order', 'customer']

    def get_lab_test(self, obj):
        return TestKitSerializer(obj).data
    
    def get_test_order(self, obj):
        try:
            test_order_obj = test_order.objects.get(lab_test_id=obj.id)
            return TestOrderSerializer(test_order_obj).data
        except test_order.DoesNotExist:
            return None
    
    def get_customer(self, obj):
        return UserInfoSerializer(obj.custom_user.user_id).data