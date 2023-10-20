from rest_framework import serializers

from test_order.models import test_order

from user_account.serializers import UserAccountSerializer
from affiliate.serializers import AffiliateSerializer

class TestOrderSerializer(serializers.ModelSerializer):

    class Meta:
        model = test_order
        fields = ['order_id', 'received_date', 'gen_report_date', 'show_report2research_date']
