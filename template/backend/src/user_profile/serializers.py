from rest_framework import serializers
from user_profile.models import custom_user

class CustomUserSerializer(serializers.ModelSerializer):
    dob = serializers.SerializerMethodField()
    class Meta:
        model = custom_user
        fields = [
            'title',
            'first_name',
            'middle_name',
            'last_name',
            'dob',
            'age_at_reg',
            'identification_card_number',
            'gender',
            'religion',
            'bmi',
            'weight',
            'height',
            'inter_call_code',
            'mobile',
            'nationality',
            # Health Information
            'have_underlying_disease',
            'have_abnormality',
            'underlying_diseases',
            'other_underlying_diseases',
            'abnormalities',
            'other_abnormalities',
        ]
    def get_dob(self, obj):
        if obj.dob:
            return obj.dob.strftime('%d/%m/%Y')