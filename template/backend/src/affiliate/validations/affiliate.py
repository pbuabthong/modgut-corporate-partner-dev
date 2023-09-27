import re
from affiliate.models import affiliate
from partner.models import partner
from django.conf import settings
def validate_contact(email):
    email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b')
    if email_pattern.search(email) is None:
        raise ValueError('กรุณากรอกอีเมลให้ถูกต้อง')

def validate_name_length(name):
    if len(name) > 256:
        raise ValueError('กรุณากรอกชื่อหน่วยงานย่อยให้มีความยาวไม่เกิน 256 ตัวอักษร')

def validate_duplicate(id, name):
    default_partner = partner.objects.get(id=settings.PARTNER_ID)
    old_aff_obj = affiliate.objects.get(id=id)
    if old_aff_obj.name != name:
        ori_aff_obj = affiliate.objects.exclude(name__in=[old_aff_obj]).filter(name=name, partner=default_partner)
        if len(ori_aff_obj):
            raise ValueError('มีหน่วยงานย่อย "{}" ในระบบแล้วกรุณาเปลี่ยนชื่อ'.format(name))

def validate_type(hos_type):
    if hos_type not in [item[1] for item in affiliate.TYPE_OF_AFFILIATES]:
        raise ValueError('มีประเภทหน่วยงานย่อย "{}" ในระบบ'.format(hos_type))

def validate_affiliate(data):
    try:
        validate_duplicate(data['aff_id'], data['name'])
        validate_name_length(data['name'])
        validate_type(data['type'])
    except ValueError as e:
        raise e