from account.models import user_display_role

MAX_SITE_ADMIN = 1
MAX_DOCTOR = 20
MAX_NURSE = 10

def get_site_admins(affiliate):
    """
    Get the site admin of the affiliate
    @param affiliate: The affiliate object
    @return: The list of site admin user objects
    """
    users = user_display_role.objects.filter(
        user__affiliate=affiliate, display_role__role__name="Site Admin"
    ).values_list("user", flat=True)

    return users
