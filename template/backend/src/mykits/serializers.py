from django.conf import settings
from qr_code.models import PACKAGE_CHOICES
from rest_framework import serializers

from mykits.models import lab_test
from affiliate.models import affiliate
from test_order.models import test_order
from account.models import User
from partner.models import partner

from test_order.serializers import TestOrderSerializer
from user_account.serializers import UserInfoSerializer
from affiliate.serializers import AffiliateSerializer
from account.serializers import AccountSerializer
from consents.serializers import ConsentSerializer

from app_utils.formatter import format_fullname


class TestKitSerializer(serializers.ModelSerializer):
    status = serializers.SerializerMethodField()
    affiliate = serializers.SerializerMethodField()
    consent = serializers.SerializerMethodField()
    test_package = serializers.SerializerMethodField()
    doctor_partner = serializers.SerializerMethodField()
    show_report2partner_date = serializers.SerializerMethodField()

    class Meta:
        model = lab_test
        fields = [
            "lab_number",
            "status",
            "partner_report_status",
            "hash_code",
            "affiliate",
            "test_package",
            "doctor_partner",
            "register_date",
            "show_report2partner_date",
            "consent",
        ]

    def get_status(self, obj):
        return obj.get_status_display()

    def get_affiliate(self, obj):
        affiliate_obj = affiliate.objects.filter(id=obj.affiliate_id).first()
        return AffiliateSerializer(affiliate_obj).data if affiliate_obj else None

    def get_test_package(self, obj):
        """
        Get the test package information
        """
        package_id = obj.test_package
        package_name = dict(PACKAGE_CHOICES)[package_id]
        return {
            "package_name": package_name,
            "package_id": package_id,
        }

    def get_doctor_partner(self, obj):
        doctor_partner_obj = User.objects.filter(id=obj.doctor_partner_id).first()
        return (
            AccountSerializer(doctor_partner_obj).data if doctor_partner_obj else None
        )

    def get_consent(self, obj):
        return ConsentSerializer(obj.consent).data

    def get_show_report2partner_date(self, obj):
        test_order_obj = test_order.objects.filter(test_kit_code=obj.hash_code).first()
        return test_order_obj.show_report2partner_date if test_order_obj else None


class TestKitRegisteredListSerializer(serializers.ModelSerializer):
    status = serializers.SerializerMethodField()
    show_report2partner_date = serializers.SerializerMethodField()
    show_report2partner_doctor_date = serializers.SerializerMethodField()
    hn = serializers.SerializerMethodField()
    customer = serializers.SerializerMethodField()
    affiliate = serializers.SerializerMethodField()
    location = serializers.SerializerMethodField()
    questionnaire_status = serializers.SerializerMethodField()

    f_first_name = serializers.CharField(source="first_name", read_only=True)
    f_middle_name = serializers.CharField(source="middle_name", read_only=True)
    f_last_name = serializers.CharField(source="last_name", read_only=True)
    f_register_date = serializers.SerializerMethodField()

    class Meta:
        model = lab_test
        fields = [
            "hash_code",
            "lab_number",
            "status",
            "partner_report_status",
            "register_date",
            "show_report2partner_date",
            "show_report2partner_doctor_date",
            "hn",
            "customer",
            "affiliate",
            "location",
            "questionnaire_status",
            # For filtering
            "f_first_name",
            "f_middle_name",
            "f_last_name",
            "f_register_date",
        ]

    def get_status(self, obj):
        return obj.get_status_display()

    def get_show_report2partner_date(self, obj):
        test_order_obj = (
            self.context["test_order_obj"] if "test_order_obj" in self.context else None
        )
        return test_order_obj.show_report2partner_date if test_order_obj else None

    def get_show_report2partner_doctor_date(self, obj):
        test_order_obj = (
            self.context["test_order_obj"] if "test_order_obj" in self.context else None
        )
        return (
            test_order_obj.show_report2partner_doctor_date if test_order_obj else None
        )

    def get_hn(self, obj):
        affiliate_customer_obj = (
            self.context["affiliate_customer_obj"]
            if "affiliate_customer_obj" in self.context
            else None
        )
        return affiliate_customer_obj.hn if affiliate_customer_obj else None

    def get_customer(self, obj):
        return format_fullname(obj.first_name, obj.middle_name, obj.last_name)

    def get_affiliate(self, obj):
        affiliate_customer_obj = (
            self.context["affiliate_customer_obj"]
            if "affiliate_customer_obj" in self.context
            else None
        )
        # TODO: Getting affiliate name directly from database if locale name implemented
        return (
            {
                "th": affiliate_customer_obj.affiliate.name_th,
                "en": affiliate_customer_obj.affiliate.name_en,
            }
            if affiliate_customer_obj
            else None
        )

    def get_location(self, obj):
        affiliate_customer_obj = (
            self.context["affiliate_customer_obj"]
            if "affiliate_customer_obj" in self.context
            else None
        )
        return (
            affiliate_customer_obj.affiliate.location
            if affiliate_customer_obj
            else None
        )

    def get_questionnaire_status(self, obj):
        """
        Return the status of the questionnaire
        """
        if obj.finished_questionnaire:
            return "finished"
        if obj.questionnaire_v2 and obj.questionnaire_v2.start_qtn:
            return "started"
        return "not_started"

    def get_f_register_date(self, obj):
        return obj.register_date.strftime("%d/%m/%Y")


class TestKitRelatedInfoSerializer(serializers.ModelSerializer):
    lab_test = serializers.SerializerMethodField()
    test_order = serializers.SerializerMethodField()
    customer = serializers.SerializerMethodField()
    disabled_questionnaire = serializers.SerializerMethodField()

    class Meta:
        model = lab_test
        fields = ["lab_test", "test_order", "customer", "disabled_questionnaire"]

    def get_lab_test(self, obj):
        return TestKitSerializer(obj).data

    def get_test_order(self, obj):
        test_order_obj = test_order.objects.filter(lab_test_id=obj.id).first()
        return TestOrderSerializer(test_order_obj).data if test_order_obj else None

    def get_customer(self, obj):
        affiliate_obj = (
            self.context["affiliate_obj"] if "affiliate_obj" in self.context else None
        )
        request = self.context["request"] if "request" in self.context else None

        # Get the historical user info
        historical_user_info = {
            "first_name": obj.first_name,
            "middle_name": obj.middle_name,
            "last_name": obj.last_name,
            "dob": obj.dob,
            "age": obj.age,
            "gender": obj.gender,
            "religion": obj.religion,
            "bmi": obj.bmi,
            "weight": obj.weight,
            "height": obj.height,
            "mobile": obj.mobile,
            "inter_call_code": obj.inter_call_code,
            "address": obj.address,
            "sub_district": obj.sub_district,
            "district": obj.district,
            "province": obj.province,
            "country": obj.country,
            "zip_code": obj.zip_code,
            "city": obj.city,
            "county": obj.county,
            "loc_state": obj.loc_state,
            "title": obj.title,
            "nationality": obj.nationality,
            "pref_lang": obj.pref_lang,
            "abnormalities": obj.abnormalities,
            "have_abnormality": obj.have_abnormality,
            "have_underlying_disease": obj.have_underlying_disease,
            "other_abnormalities": obj.other_abnormalities,
            "other_underlying_diseases": obj.other_underlying_diseases,
            "underlying_diseases": obj.underlying_diseases,
        }

        return UserInfoSerializer(
            obj.custom_user.user_id, context={"affiliate_obj": affiliate_obj, "historical_user_info": historical_user_info, "request": request }
        ).data

    def get_disabled_questionnaire(self, obj):
        partner_obj = partner.objects.get(id=settings.PARTNER_ID)
        return not partner_obj.C1_is_lifestyle_questionnaire_required
