def get_visitor_ip_address(request):
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0]
    else:
        ip = request.META.get("REMOTE_ADDR")
    return ip


def get_current_site_protocol(request):
    """
    Return protocol of given request
    """
    return "https" if request.is_secure() else "http"


def strip_whitespace(text):
    # \u200b is mysterious square from mobile
    return text.replace("\u200b", " ").strip()
