from rest_framework import serializers

from user_account.models import customer
from mykits.models import lab_test
from user_profile.models import custom_user

class UserAccountSerializer(serializers.ModelSerializer):
    affiliate = serializers.SerializerMethodField()
    hn = serializers.SerializerMethodField()
    registeredKitAmount = serializers.SerializerMethodField()
    class Meta:
        model = customer
        fields = ['id', 'first_name', 'middle_name', 'last_name', 'affiliate', 'hn', 'registeredKitAmount']
    
    # TODO: when DB design confirmation
    def get_affiliate(self, obj):
        return {'id': 1, 'name':'โรงพยาบาลกรุงเทพ ซอยศูนย์วิจัย', 'location': 'กรุงเทพฯ', "type": "Hospital", "email": "test@hospital.com", "status": "active"}
    
    # TODO: when DB design confirmation
    def get_hn(self, obj):
        return '01-02-%06d'%obj.id
    
    def get_registeredKitAmount(self, obj):
        custom_user_obj = custom_user.objects.filter(user_id = obj.id)
        if len(custom_user_obj):
            lab_test_obj = lab_test.objects.filter(custom_user=custom_user_obj[0])
            return len(lab_test_obj)
        return 0