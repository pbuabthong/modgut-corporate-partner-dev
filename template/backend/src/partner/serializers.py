from rest_framework import serializers
from partner.models import partner

class PartnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = partner
        fields = ['id', 'name', 'type', 'location', 'domain_slug', 'primary_email', 'inter_call_code', 'primary_mobile']
