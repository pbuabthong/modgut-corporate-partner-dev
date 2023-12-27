from django.contrib.auth import get_user_model

from app_utils.formatter import format_fullname

from rest_framework import serializers

from consents.models import consent

User = get_user_model()

class ConsentSerializer(serializers.ModelSerializer):
    amount = serializers.SerializerMethodField()
    requester = serializers.SerializerMethodField()

    class Meta:
        model = consent
        fields = ['consent_date', 'consent_destination', 'type', 'requester', 'amount']

    def get_requester(self, obj):
        """
        Get requester of consent
        """
        # TODO: Hide requester info on different partner
        account_user_obj = User.objects.filter(id=obj.requester).first()
        if account_user_obj:
            return format_fullname(account_user_obj.first_name, account_user_obj.middle_name, account_user_obj.last_name)
        return None

    def get_amount(self, obj):
        """
        Get amount of time user has consented to
        """
        return consent.objects.filter(user_id=obj.user_id).count()