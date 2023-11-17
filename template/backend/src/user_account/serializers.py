from rest_framework import serializers

from user_account.models import customer
from user_profile.models import custom_user
from mykits.models import lab_test
from affiliate.models import affiliate_customer
from consents.models import consent

from user_profile.serializers import CustomUserSerializer
from affiliate.serializers import AffiliateSerializer

from app_utils.censor import censor_string
from app_utils.formatter import format_fullname

class UserAccountSerializer(serializers.ModelSerializer):
    affiliate = serializers.SerializerMethodField()
    hn = serializers.SerializerMethodField()
    registered_kit_amount = serializers.SerializerMethodField()
    status = serializers.SerializerMethodField()
    class Meta:
        model = customer
        fields = ['id', 'first_name', 'middle_name', 'last_name', 'affiliate', 'hn', 'registered_kit_amount', 'status']
    
    # TODO: when DB design confirmation
    def get_affiliate(self, obj, affiliate_id=None):
        affiliate_customer_objs = affiliate_customer.objects.filter(customer_id=obj.id)
        if not len(affiliate_customer_objs):
            return None
        affiliate_customer_obj = affiliate_customer_objs[0]
        affiliate_obj = affiliate_customer_obj.affiliate
        return AffiliateSerializer(affiliate_obj).data
    
    # TODO: when DB design confirmation
    def get_hn(self, obj):
        affiliate_customer_objs = affiliate_customer.objects.filter(customer_id=obj.id)
        if not len(affiliate_customer_objs):
            return None
        return affiliate_customer_objs[0].hn
    
    def get_registered_kit_amount(self, obj):
        custom_user_obj = custom_user.objects.filter(user_id = obj.id)
        if len(custom_user_obj):
            lab_test_obj = lab_test.objects.filter(custom_user=custom_user_obj[0])
            return len(lab_test_obj)
        return 0
    
    def get_status(self, obj):
        """
        Get consent status of user (consented/unconsented)
        """
        active_consent_objs = consent.objects.filter(user=obj.id, status='active')
        return active_consent_objs[0].type if len(active_consent_objs) else 'Not Consented'
    
    # TODO: Get channel of consent (Email/Mobile/Paper-based)

class UserInfoSerializer(UserAccountSerializer):
    custom_user = serializers.SerializerMethodField()
    class Meta:
        model = customer
        fields = ['id', 'hn', 'custom_user']

    def get_custom_user(self, obj):
        custom_user_obj = custom_user.objects.filter(user_id = obj.id)
        if not len(custom_user_obj):
            return None
        custom_user_obj = custom_user_obj[0]
        return CustomUserSerializer(custom_user_obj).data
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        custom_user_data = data.pop('custom_user', {})
        data.update(custom_user_data)
        return data

class ExistingUserSerializer(serializers.ModelSerializer):
    fullname = serializers.SerializerMethodField()
    identification_card_number = serializers.SerializerMethodField()
    is_partner_customer = serializers.SerializerMethodField()
    class Meta:
        model = customer
        fields = ['id', 'fullname', 'identification_card_number', 'is_partner_customer']

    def get_fullname(self, obj):
        return format_fullname(obj.first_name, obj.middle_name, obj.last_name)

    def get_identification_card_number(self, obj):
        """
        Get identification_card_number with censoring (Show only 4 digits from the tail)
        """
        custom_user_objs = custom_user.objects.filter(user_id = obj.id)
        if not len(custom_user_objs):
            return None
        custom_user_obj = custom_user_objs[0]
        if not custom_user_obj.identification_card_number:
            return None
        return censor_string(custom_user_obj.identification_card_number, shown_count=4, shown_tail=True)
    
    def get_is_partner_customer(self, obj):
        """
        Return flag if user is already be a partner customer
        """
        request = self.context.get('request', None)
        if not request:
            return False
        if request.user.belong_admin_unit:
            affiliate_customer_objs = affiliate_customer.objects.filter(customer_id=obj.id, affiliate__partner=request.user.partner)
        else:
            affiliate_customer_objs = affiliate_customer.objects.filter(customer_id=obj.id, affiliate=request.user.affiliate)
        return len(affiliate_customer_objs) > 0

