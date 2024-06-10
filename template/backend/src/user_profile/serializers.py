from rest_framework import serializers
from user_profile.models import custom_user

class CustomUserSerializer(serializers.ModelSerializer):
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
            'pref_lang',
            'notify_lang',
            # Health Information
            'have_underlying_disease',
            'have_abnormality',
            'underlying_diseases',
            'other_underlying_diseases',
            'abnormalities',
            'other_abnormalities',
        ]

class CustomParentSerializer(serializers.ModelSerializer):
    class Meta:
        model = custom_user
        fields = [
            'title',
            'first_name',
            'middle_name',
            'last_name',
            'identification_card_number',
            'inter_call_code',
            'mobile',
            'nationality',
        ]