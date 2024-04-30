from rest_framework import serializers
from partner.models import partner
from qr_code.models import master_qr_table


class PartnerSerializer(serializers.ModelSerializer):
    B3_1_noti_from_partner_to_affiliate_required = serializers.SerializerMethodField()
    accepted_test_kits = serializers.SerializerMethodField()

    class Meta:
        model = partner
        fields = [
            "id",
            "name_th",
            "name_en",
            "type",
            "location",
            "primary_email",
            "inter_call_code",
            "primary_mobile",
            # Accepted Businesses and Distributors
            "accepted_test_kits",
            # Workflow Configuration
            "A1_1_is_order_noti_from_modgut_to_partner_customer_allowed",
            "A1_1_1_day2delay_send_report",
            "A1_2_is_market_noti_from_modgut_to_partner_customer_allowed",
            "B1_email_notification_language",
            "B2_noti_recipient_org",
            "B2_1_noti_from_modgut_to_partner_email",
            "B2_2_noti_from_modgut_to_partner_doctor",
            "B3_1_noti_from_partner_to_affiliate_required",
            "B4_1_noti_from_affiliate_to_partner_required",
            "B4_2_noti_from_affiliate_to_partner_email",
            "C1_is_lifestyle_questionnaire_required",
            "C1_1_is_lifestyle_questionnaire_mandatory",
            # Web Configuration
            "domain_slug",
            "ext_ip",
            "app_ver",
        ]

    def get_B3_1_noti_from_partner_to_affiliate_required(self, obj):
        return True  # Always return True due to the requirement of the project

    def get_accepted_test_kits(self, obj):
        accepted_list = obj.accepted_test_kits
        result = []
        # Get package from master_qr_table
        for i in accepted_list:
            packages = master_qr_table.objects.filter(
                business=i["business"], distributor=i["distributor"]
            )
            i["packages"] = []
            for package in packages:
                i["packages"].append(package.package)
            result.append(i)
        return result
