from rest_framework import serializers

from consents.models import consent

class ConsentSerializer(serializers.ModelSerializer):
    amount = serializers.SerializerMethodField()

    class Meta:
        model = consent
        fields = ['consent_date', 'consent_destination', 'type', 'requester', 'amount']

    def get_amount(self, obj):
        """
        Get amount of time user has consented to
        """
        return 1 # TODO: implement this