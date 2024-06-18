from rest_framework import serializers
from user_profile.models import custom_user
from user_account.models import customer
from affiliate.models import affiliate_customer


class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = custom_user
        fields = [
            "title",
            "first_name",
            "middle_name",
            "last_name",
            "dob",
            "age_at_reg",
            "identification_card_number",
            "gender",
            "religion",
            "bmi",
            "weight",
            "height",
            "inter_call_code",
            "mobile",
            "nationality",
            "pref_lang",
            "notify_lang",
            # Health Information
            "have_underlying_disease",
            "have_abnormality",
            "underlying_diseases",
            "other_underlying_diseases",
            "abnormalities",
            "other_abnormalities",
        ]


class CustomParentSerializer(serializers.ModelSerializer):
    class Meta:
        model = custom_user
        fields = [
            "title",
            "first_name",
            "middle_name",
            "last_name",
            "identification_card_number",
            "inter_call_code",
            "mobile",
            "nationality",
        ]


class BasicInfoSerializer(serializers.ModelSerializer):
    id = serializers.SerializerMethodField()
    hn = serializers.SerializerMethodField()
    parent_id = serializers.SerializerMethodField()
    relation = serializers.SerializerMethodField()

    class Meta:
        model = custom_user
        fields = [
            "id",
            "hn",
            "nationality",
            "identification_card_number",
            "title",
            "first_name",
            "middle_name",
            "last_name",
            "dob",
            "age_at_reg",
            "gender",
            "parent_id",
            "relation"
        ]

    def get_id(self, obj):
        customer_id = self.context.get("customer_id", None)
        if not customer_id:
            return None
        return customer_id
    
    def get_hn(self, obj):
        customer_id = self.context.get("customer_id", None)
        affiliate = self.context.get("affiliate", None)
        if not customer_id or not affiliate_customer:
            return None
        is_affiliate_customer = affiliate_customer.objects.filter(customer_id=customer_id, affiliate=affiliate).exists()
        if is_affiliate_customer:
            affiliate_customer_obj = affiliate_customer.objects.get(customer_id=customer_id, affiliate=affiliate)
            return affiliate_customer_obj.hn
        return ""

    def get_parent_id(self, obj):
        customer_id = self.context.get("customer_id", None)
        if not customer_id:
            return None
        customer_obj = customer.objects.get(pk=customer_id)
        if customer_obj.parent:
            return customer_obj.parent.id
        return None
    
    def get_relation(self, obj):
        customer_id = self.context.get("customer_id", None)
        if not customer_id:
            return None
        customer_obj = customer.objects.get(pk=customer_id)
        return customer_obj.relation
