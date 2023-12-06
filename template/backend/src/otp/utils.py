from datetime import timedelta

from django.utils import timezone
from app_utils.helpers import get_visitor_ip_address

from otp.models import OtpToken

def is_otp_on_cooldown(type, request):
    """
    Check if the user is on 30s cooldown.
    """
    user_ip = get_visitor_ip_address(request)
    last_30s_token = OtpToken.objects.filter(type=type, requestor_ip=user_ip, created_at__gt=(timezone.now() - timedelta(seconds=30))).exists()
    return bool(last_30s_token)


def is_otp_too_many(request):
    """
    Check if the user is rate limited.
    """
    user_ip = get_visitor_ip_address(request)
    today_otp_token = OtpToken.objects.filter(channel__in=["mobile", "both"], requestor_ip=user_ip, created_at__date=timezone.now().date()).count()
    return today_otp_token >= 10
