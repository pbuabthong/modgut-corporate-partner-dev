def get_visitor_ip_address(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def get_current_site_protocol(request):
    """
        Return protocol of given request
    """
    return 'https' if request.is_secure() else 'http'

def strip_whitespace(text):
    # \u200b is mysterious square from mobile
    return text.replace(u'\u200b',' ').strip()

def get_project_from_hash_code(hash_code):
    """
        Return research project object from hash_code
    """
    from qr_code.models import qr_table
    from django.shortcuts import get_object_or_404

    return get_object_or_404(qr_table, hash_code=hash_code).research_project

def get_project_from_qtn_id(qtn_id):
    """
        Return research project object from qtn id
    """
    from mykits.models import lab_test
    from django.shortcuts import get_object_or_404

    lab_test_obj = get_object_or_404(lab_test, questionnaire_v2__id=qtn_id)
    return get_project_from_hash_code(lab_test_obj.hash_code)
