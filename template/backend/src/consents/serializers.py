from django.contrib.auth import get_user_model

from app_utils.formatter import format_fullname

from rest_framework import serializers

from consents.models import consent

User = get_user_model()


class ConsentSerializer(serializers.ModelSerializer):
    consent_requester = serializers.SerializerMethodField()
    amount = serializers.SerializerMethodField()
    consent_type = serializers.SerializerMethodField()
    consent_method = serializers.SerializerMethodField()

    class Meta:
        model = consent
        fields = [
            "consent_date",
            "consent_destination",
            "consent_type",
            "consent_method",
            "consent_requester",
            "amount",
        ]

    def get_consent_requester(self, obj):
        """
        Get requester of consent
        """
        # TODO: Hide requester info on different partner
        account_user_obj = User.objects.filter(id=obj.consent_requester).first()
        if account_user_obj:
            return format_fullname(
                account_user_obj.first_name,
                account_user_obj.middle_name,
                account_user_obj.last_name,
            )
        return None

    def get_consent_type(self, obj):
        """
        Get consent type
        """
        return obj.get_consent_type_display()
    
    def get_consent_method(self, obj):
        """
        Get consent method
        """
        return obj.get_consent_method_display()
    
    def get_amount(self, obj):
        """
        Get amount of time user has consented to
        """
        return consent.objects.filter(user_id=obj.user_id).count()
