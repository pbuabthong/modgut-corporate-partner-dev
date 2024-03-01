from rest_framework import serializers

from affiliate.models import affiliate


class AffiliateSerializer(serializers.ModelSerializer):
    class Meta:
        model = affiliate
        fields = [
            "id",
            "location",
            "type",
            "primary_email",
            "is_active",
            "name_th",
            "name_en",
        ]
