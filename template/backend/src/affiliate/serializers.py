from rest_framework import serializers

from affiliate.models import affiliate


class AffiliateSerializer(serializers.ModelSerializer):
    f_type_th = serializers.CharField(source="get_type_display")
    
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
            # For filtering
            "f_type_th",
        ]
