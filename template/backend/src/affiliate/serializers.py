from rest_framework import serializers

from affiliate.models import affiliate

class AffiliateSerializer(serializers.ModelSerializer):
    # TODO: Remove these lines when we have a proper translation
    name_th = serializers.CharField(source='name')
    name_en = serializers.SerializerMethodField()
    class Meta:
        model = affiliate
        fields = ['id', 'location', 'type', 'primary_email', 'is_active', 'name_th', 'name_en']

    def get_name_en(self, obj):
        return f'[EN] {obj.name}'
