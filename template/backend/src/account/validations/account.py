from django.contrib.auth import get_user_model
from affiliate.models import affiliate

from app_utils.role import ADMIN_UNIT_ROLES, AFFILIATE_ROLES

import re

User = get_user_model()

VALID_ROLE = ADMIN_UNIT_ROLES + AFFILIATE_ROLES

def validate_name(name, name_type):
    type_of_name = {'first_name': 'ชื่อจริง', 'middle_name': 'ชื่อกลาง', 'last_name': 'นามสกุล'}[name_type]

    if name_type in ['first_name', 'last_name'] and (name.strip() == '' or name is None):
        raise ValueError('กรุณากรอก{}'.format(type_of_name))

    if name is not None and len(name) > 150:
        
        raise ValueError('{}ต้องมีความยาวไม่เกิน 150 ตัวอักษร'.format(type_of_name))

def validate_contact(email, account_mobile):
    email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b')
    regex_thai_account_mobile = re.compile(r"(^(0{1})+([0-9]{9})$)")
    if email_pattern.search(email) is None:
        raise ValueError('กรุณากรอกอีเมลให้ถูกต้อง')
    if regex_thai_account_mobile.search(account_mobile) is None:
        raise ValueError('กรุณากรอกเบอร์มือถือให้ถูกต้อง')

def validate_role(role):
    if role['system_role'] not in VALID_ROLE:
        raise ValueError('ไม่มีบทบาท {} ในระบบ'.format(role))

def validate_affiliate(affiliate_id):
    affiliates = affiliate.objects.filter(id=affiliate_id)
    if not len(affiliates):
        raise ValueError('ไม่มีหน่วยงานย่อย "{}" ในระบบ'.format(affiliate))

def validate_account_info(data):
    try:
        validate_name(data['first_name'], 'first_name')
        validate_name(data['middle_name'], 'middle_name')
        validate_name(data['last_name'], 'last_name')
        # TODO: Uncomment if necessary else delete it
        # validate_contact(data['email'], data['mobile'])
        validate_role(data['role'])
        validate_affiliate(data['affiliate_id'])
    except ValueError as e:
        raise e
    
def validate_maximum_accounts(number_of_new_accounts, system_role, partner_obj, affiliate_obj):
    """
    Validate limit number of account on each role
    """
    # Get current number of accounts
    if system_role in ADMIN_UNIT_ROLES:
        current_number_of_accounts = User.objects.filter(role__name=system_role, partner=partner_obj).count()
    else:
        current_number_of_accounts = User.objects.filter(role__name=system_role, partner=partner_obj, affiliate=affiliate_obj).count()

    # Get maximum number of accounts
    if system_role == 'Super Admin':
        maximum = partner_obj.max_super_admin
    elif system_role == 'Admin':
        maximum = partner_obj.max_admin
    elif system_role == 'Site Admin':
        maximum = affiliate_obj.max_site_admin
    elif system_role == 'Doctor':
        maximum = affiliate_obj.max_doctor
    elif system_role == 'Nurse':
        maximum = affiliate_obj.max_nurse
    else:
        maximum = -1

    return True if maximum == -1 else current_number_of_accounts + number_of_new_accounts <= maximum
