from rest_framework import serializers

from affiliate.models import affiliate


class AffiliateSerializer(serializers.ModelSerializer):
    type_th = serializers.CharField(source="get_type_display")
    
    class Meta:
        model = affiliate
        fields = [
            "id",
            "location",
            "type",
            "type_th",
            "primary_email",
            "is_active",
            "name_th",
            "name_en",
        ]
