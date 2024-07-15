from django.conf import settings
from django.shortcuts import get_object_or_404

from rest_framework import serializers

from user_account.models import customer
from user_profile.models import custom_user
from mykits.models import lab_test, UNDERGOING_STATUS
from affiliate.models import affiliate_customer
from consents.models import consent
from customer.models import register_with_partner

from user_profile.serializers import CustomUserBasicInfoSerializer, CustomUserSerializer, CustomParentSerializer
from affiliate.serializers import AffiliateSerializer

from app_utils.censor import censor_string
from app_utils.formatter import format_fullname
from customer.utils import check_is_affiliate_customer, check_customer_clientship_status

class UserAccountSerializer(serializers.ModelSerializer):
    affiliate = serializers.SerializerMethodField()
    hn = serializers.SerializerMethodField()
    number_of_registered_kit = serializers.SerializerMethodField()
    status = serializers.SerializerMethodField()

    class Meta:
        model = customer
        fields = [
            "id",
            "first_name",
            "middle_name",
            "last_name",
            "affiliate",
            "hn",
            "number_of_registered_kit",
            "status",
        ]

    def get_affiliate(self, obj):
        # Get identifier from context
        request = self.context["request"] if "request" in self.context else None
        affiliate_obj = (
            self.context["affiliate_obj"] if "affiliate_obj" in self.context else None
        )

        # If not affiliate_obj, get affiliate from request
        if not affiliate_obj:
            # If not request, return None
            if not request:
                return None
            # Get affiliate from request
            affiliate_customer_objs = affiliate_customer.objects.filter(
                customer_id=obj.id, affiliate=request.user.affiliate
            )
            if not len(affiliate_customer_objs):
                return None
            affiliate_customer_obj = affiliate_customer_objs[0]
            affiliate_obj = affiliate_customer_obj.affiliate

        return AffiliateSerializer(affiliate_obj).data

    def get_hn(self, obj):
        # Get identifier from context
        request = self.context["request"] if "request" in self.context else None
        affiliate_obj = (
            self.context["affiliate_obj"] if "affiliate_obj" in self.context else None
        )
        affiliate_identifier = affiliate_obj or (
            request.user.affiliate if request else None
        )
        # Get hn from affiliate_customer
        affiliate_customer_obj = affiliate_customer.objects.filter(
            customer_id=obj.id, affiliate=affiliate_identifier
        ).first()
        return affiliate_customer_obj.hn if affiliate_customer_obj else "" # ! HN should be return as empty string if not found (to prevent NoneType error)

    def get_number_of_registered_kit(self, obj):
        """
        Get amount of registered kits of user separate by affiliate
        """
        custom_user_obj = custom_user.objects.filter(user_id=obj.id).first()
        if custom_user_obj:
            lab_test_objs = lab_test.objects.filter(custom_user=custom_user_obj)
            return len(lab_test_objs)
        return 0

    def get_status(self, obj):
        """
        Get consent status of user (consented/unconsented)
        """
        active_consent_objs = consent.objects.filter(user=obj.id, status="active")
        return (
            active_consent_objs[0].consent_type if len(active_consent_objs) else "Not Consented"
        )


class AffiliateCustomerSerializer(serializers.ModelSerializer):
    affiliate = serializers.SerializerMethodField()
    number_of_registered_kit = serializers.SerializerMethodField()

    class Meta:
        model = affiliate_customer
        fields = ["hn", "affiliate", "number_of_registered_kit"]

    def get_affiliate(self, obj):
        return AffiliateSerializer(obj.affiliate).data

    def get_number_of_registered_kit(self, obj):
        """
        Get amount of registered kits of user separate by affiliate
        """
        custom_user_obj = custom_user.objects.filter(user_id_id=obj.customer_id).first()
        if custom_user_obj:
            lab_test_objs = lab_test.objects.filter(
                custom_user=custom_user_obj, affiliate_id=obj.affiliate.id
            )
            return len(lab_test_objs)
        return 0


class AffiliateCustomerDetailedSerializer(AffiliateCustomerSerializer):
    id = serializers.SerializerMethodField()
    title = serializers.SerializerMethodField()
    first_name = serializers.SerializerMethodField()
    middle_name = serializers.SerializerMethodField()
    last_name = serializers.SerializerMethodField()
    pref_lang = serializers.SerializerMethodField()
    status = serializers.SerializerMethodField()
    parent_id = serializers.SerializerMethodField()
    account_type = serializers.SerializerMethodField()
    register_status = serializers.SerializerMethodField()

    class Meta:
        model = affiliate_customer
        fields = [
            "id",
            "title",
            "first_name",
            "middle_name",
            "last_name",
            "pref_lang",
            "affiliate",
            "hn",
            "number_of_registered_kit",
            "status",
            "account_type",
            "parent_id",
            "register_status"
        ]

    def get_id(self, obj):
        return obj.customer_id
    
    def get_title(self, obj):
        custom_user_obj = self.context["custom_users"].get(obj.customer_id)
        return custom_user_obj.title

    def get_first_name(self, obj):
        customer_obj = self.context["customers"].get(obj.customer_id)
        return customer_obj.first_name

    def get_middle_name(self, obj):
        customer_obj = self.context["customers"].get(obj.customer_id)
        return customer_obj.middle_name

    def get_last_name(self, obj):
        customer_obj = self.context["customers"].get(obj.customer_id)
        return customer_obj.last_name
    
    def get_pref_lang(self, obj):
        custom_user_obj = self.context["custom_users"].get(obj.customer_id)
        return custom_user_obj.pref_lang

    def get_status(self, obj):
        """
        Get consent status of user (consented/unconsented)
        """
        active_consent_objs = consent.objects.filter(
            user=obj.customer_id, status="active"
        )
        return (
            active_consent_objs[0].consent_method if len(active_consent_objs) else "Not Consented"
        )
        
    def get_account_type(self, obj):
        customer_obj = customer.objects.get(pk=obj.customer_id)
        if customer_obj.parent:
            return "minor"
        return "adult"

    def get_parent_id(self, obj):
        customer_obj = self.context["customers"].get(obj.customer_id)
        return customer_obj.parent_id
    
    def get_register_status(self, obj):
        custom_user_obj = get_object_or_404(custom_user, user_id=obj.customer_id)
        return not lab_test.objects.filter(
                custom_user=custom_user_obj.id, status__in=UNDERGOING_STATUS
            ).exists()

class UserInfoSerializer(UserAccountSerializer):
    custom_user = serializers.SerializerMethodField()
    affiliates = serializers.SerializerMethodField()
    parent_id = serializers.SerializerMethodField()
    parent_profile = serializers.SerializerMethodField()

    class Meta:
        model = customer
        fields = ["id", "hn", "custom_user", "affiliates", "allow_edit_by_third_party", "relation", "parent_id", "parent_profile"]

    def get_custom_user(self, obj):
        custom_user_obj = custom_user.objects.filter(user_id=obj.id).first()
        if not custom_user_obj:
            return None
        return CustomUserSerializer(custom_user_obj).data
    
    # ! This should be remove and send only parent_profile instead
    def get_parent_id(self, obj):
        if obj.parent:
            return obj.parent.id
        return None
    
    def get_parent_profile(self, obj):
        # Get request from context, if not exist, return None
        request = self.context["request"] if "request" in self.context else None
        affiliate_obj = self.context["affiliate_obj"] if "affiliate_obj" in self.context else None
        if not request:
            return None
        if not request.user.is_authenticated and not affiliate_obj:
            return None
        
        # If user is not minor, return None
        if not obj.parent:
            return None

        parent_data = ParentUserSerializer(
            obj.parent,
            context={ "affiliate_id": request.user.affiliate.id if request.user.is_authenticated else affiliate_obj, "minor_relation": obj.relation }
        ).data

        return parent_data

    def get_affiliates(self, obj):
        """
        Get list of affiliates that user is registered,
        if user is `belong_admin_unit`, only return all affiliates that user's partner has,
        otherwise, only return affiliate that user is belong to
        """
        # Get request from context
        request = self.context["request"] if "request" in self.context else None
        affiliate_obj = self.context["affiliate_obj"] if "affiliate_obj" in self.context else None
        if not request:
            return []
        if not request.user.is_authenticated and not affiliate_obj:
            return []

        # Get affiliate_customer objects
        if request.user.is_authenticated and request.user.belong_admin_unit:
            affiliate_customer_objs = affiliate_customer.objects.filter(
                customer_id=obj.id, affiliate__partner=request.user.partner
            )
        else:
            affiliate_customer_objs = affiliate_customer.objects.filter(
                customer_id=obj.id, affiliate=request.user.affiliate if request.user.is_authenticated else affiliate_obj
            )

        if not len(affiliate_customer_objs):
            return []

        return AffiliateCustomerSerializer(affiliate_customer_objs, many=True).data

    def to_representation(self, instance):
        data = super().to_representation(instance)
        custom_user_data = data.pop("custom_user", {})
        
        # Replace custom_user_data values with the historical_user_info if exist
        historical_user_info = self.context.get("historical_user_info", {})
        if historical_user_info:
            custom_user_data.update(historical_user_info)

        if custom_user_data: # ! This should be check to prevent NoneType error
            data.update(custom_user_data)
            
        return data



class UserBasicInfoSerializer(serializers.ModelSerializer):
    hn = serializers.SerializerMethodField()
    parent_id = serializers.SerializerMethodField()
    parent_profile = serializers.SerializerMethodField()
    custom_user = serializers.SerializerMethodField()

    class Meta:
        model = customer
        fields = [
            "id",
            "hn",
            "custom_user",
            "parent_id",
            "parent_profile",
            "relation"
        ]
    
    def get_hn(self, obj):
        """
        Get HN of user
        """
        affiliate_id = self.context.get("affiliate_id", None)

        # No affiliate ID provided, return empty string
        if not affiliate_id:
            return "" # ! HN should be return as empty string if not found (to prevent NoneType error)"
        
        # Get HN of user
        affiliate_customer_obj = affiliate_customer.objects.filter(customer_id=obj.id, affiliate_id=affiliate_id).first()
        if affiliate_customer_obj:
            return affiliate_customer_obj.hn
        return "" # ! HN should be return as empty string if not found (to prevent NoneType error)
    
    # ! This should be remove and send only parent_profile instead
    def get_parent_id(self, obj):
        if obj.parent:
            return obj.parent.id
        return None
    
    def get_parent_profile(self, obj):
        """
        Get parent profile of user
        """
        if not obj.parent:
            return None
        return ParentUserSerializer(obj.parent, context={"minor_id": obj.relation}).data
    
    def get_custom_user(self, obj):
        """
        Get user profile of user
        """
        custom_user_obj = custom_user.objects.filter(user_id=obj.id).first()
        if custom_user_obj:
            return CustomUserBasicInfoSerializer(custom_user_obj).data
        return None
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        custom_user_data = data.pop("custom_user", {})
        if custom_user_data: # ! This should be check to prevent NoneType error
            data.update(custom_user_data)
        return data


class ParentUserSerializer(serializers.ModelSerializer):
    hn = serializers.SerializerMethodField()
    relation = serializers.SerializerMethodField()
    custom_user = serializers.SerializerMethodField()

    class Meta:
        model = customer
        fields = [
            "id",
            "hn",
            "relation",
            "custom_user"
        ]

    def get_hn(self, obj):
        """
        Get HN of user
        """
        affiliate_id = self.context.get("affiliate_id", None)

        # No affiliate ID provided, return None
        if not affiliate_id:
            return "" # ! HN should be return as empty string if not found (to prevent NoneType error)
        
        # Get HN of user
        affiliate_customer_obj = affiliate_customer.objects.filter(customer_id=obj.id, affiliate_id=affiliate_id).first()
        if affiliate_customer_obj:
            return affiliate_customer_obj.hn
        return "" # ! HN should be return as empty string if not found (to prevent NoneType error)
    
    def get_relation(self, obj):
        """
        Get minor relation to this parent user
        """
        return self.context.get("minor_relation", None)


    def get_custom_user(self, obj):
        """
        Get custom user
        """
        custom_user_obj = custom_user.objects.filter(user_id_id=obj.id).first()
        if not custom_user_obj:
            return None
        return CustomParentSerializer(custom_user_obj).data
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        custom_user_data = data.pop("custom_user", {})
        if custom_user_data: # ! This should be check to prevent NoneType error
            data.update(custom_user_data)
        return data

class ExistingUserSerializer(serializers.ModelSerializer):
    fullname = serializers.SerializerMethodField()
    identification_card_number = serializers.SerializerMethodField()
    is_unregistered = serializers.SerializerMethodField()
    is_partner_customer = serializers.SerializerMethodField()
    is_affiliate_customer = serializers.SerializerMethodField()
    has_hn = serializers.SerializerMethodField()
    account_type = serializers.SerializerMethodField()
    parent_id = serializers.SerializerMethodField()

    class Meta:
        model = customer
        fields = [
            "id",
            "fullname",
            "identification_card_number",
            "is_unregistered",
            "is_partner_customer",
            "is_affiliate_customer",
            "has_hn",
            "account_type",
            "parent_id"
        ]

    def get_fullname(self, obj):
        return format_fullname(obj.first_name, obj.middle_name, obj.last_name)

    def get_identification_card_number(self, obj):
        """
        Get identification_card_number with censoring (Show only 4 digits from the tail)
        """
        custom_user_objs = custom_user.objects.filter(user_id=obj.id)
        if not len(custom_user_objs):
            return None
        custom_user_obj = custom_user_objs[0]
        if not custom_user_obj.identification_card_number:
            return None
        return censor_string(
            custom_user_obj.identification_card_number, shown_count=4, shown_tail=True
        )
    
    def get_is_unregistered(self, obj):
        """
        Return flag if user is an active customer of current partner
        """
        return register_with_partner.objects.filter(customer_id=obj.id, partner_id=settings.PARTNER_ID, clientship_status="unregistered").exists()

    def get_is_partner_customer(self, obj):
        """
        Return flag if user is already be a partner customer
        """
        request = self.context.get("request", None)
        if not request:
            return False
        return check_customer_clientship_status(obj.id, request.user.partner)

    def get_is_affiliate_customer(self, obj):
        """
        Return flag if user is already be a affiliate customer
        """
        request = self.context.get("request", None)
        if not request:
            return False
        return check_is_affiliate_customer(obj.id, request.user.affiliate)
    
    def get_has_hn(self, obj):
        """
        Return flag if user has HN
        """
        request = self.context.get("request", None)
        if not request:
            return False
        return affiliate_customer.objects.filter(customer_id=obj.id, affiliate_id=request.user.affiliate).exclude(hn="").exists()
    
    def get_account_type(self, obj):
        if obj.parent:
            return "minor"
        return "adult"
    
    def get_parent_id(self, obj):
        if (obj.parent):
            return obj.parent.id
        return None
