from django.contrib.auth import get_user_model
from django.conf import settings

from app_utils.formatter import format_fullname
from app_utils.datetime import convert_date

from rest_framework import serializers

from consents.models import consent
from customer.models import register_with_partner
from user_account.models import customer

import os

User = get_user_model()


class ConsentSerializer(serializers.ModelSerializer):
    consent_requester = serializers.SerializerMethodField()
    amount = serializers.SerializerMethodField()
    consent_method = serializers.SerializerMethodField()
    consent_type = serializers.SerializerMethodField()
    file_path = serializers.SerializerMethodField()
    consent_provider = serializers.SerializerMethodField()

    class Meta:
        model = consent
        fields = [
            "consent_date",
            "consent_destination",
            "consent_method",
            "consent_type",
            "consent_requester",
            "amount",
            "file_path",
            "consent_provider"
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

    def get_consent_method(self, obj):
        """
        Get consent method
        """
        return obj.consent_method

    def get_consent_type(self, obj):
        """
        Get consent type
        """
        return obj.consent_type

    def get_amount(self, obj):
        """
        Get amount of time user has consented to
        """
        return consent.objects.filter(user_id=obj.user_id).count()

    def get_file_path(self, obj):
        file_path = os.path.join(obj.hash_path, obj.real_path)
        # ! Replace `\\` to `/` for Windows
        if os.name == "nt":
            return file_path.replace("\\", "/")
        return file_path
    
    def get_consent_provider(self, obj):
        customer_user_obj = customer.objects.filter(id=obj.consent_provider_id).first()
        if customer_user_obj:
            return format_fullname(
                customer_user_obj.first_name,
                customer_user_obj.middle_name,
                customer_user_obj.last_name,
            )
        return None


class RegPartnerSerializer(serializers.ModelSerializer):
    permission_requester = serializers.SerializerMethodField()
    amount = serializers.SerializerMethodField()
    permission_method = serializers.SerializerMethodField()
    permission_type = serializers.SerializerMethodField()
    file_path = serializers.SerializerMethodField()

    class Meta:
        model = register_with_partner
        fields = [
            "permission_date",
            "permission_destination",
            "permission_method",
            "permission_type",
            "permission_requester",
            "amount",
            "file_path",
        ]

    def get_permission_requester(self, obj):
        """
        Get requester of permission
        """
        account_user_obj = User.objects.filter(id=obj.permission_requester.id).first()
        if account_user_obj:
            return format_fullname(
                account_user_obj.first_name,
                account_user_obj.middle_name,
                account_user_obj.last_name,
            )
        return None

    def get_permission_method(self, obj):
        """
        Get permission method
        """
        return obj.permission_method

    def get_permission_type(self, obj):
        """
        Get permission type
        """
        customer_obj = customer.objects.get(id=obj.customer_id)
        if customer_obj.parent is not None:
            return "minor"
        return "adult"

    def get_amount(self, obj):
        """
        Get amount of time user has permission to
        """
        return register_with_partner.objects.filter(customer_id=obj.customer_id, partner_id=settings.PARTNER_ID).count()

    def get_file_path(self, obj):
        file_path = os.path.join(obj.hash_path, obj.real_path)
        # ! Replace `\\` to `/` for Windows
        if os.name == "nt":
            return file_path.replace("\\", "/")
        return file_path
