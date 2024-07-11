from django.apps import AppConfig
from django.db.models.signals import post_migrate
from django.conf import settings

def assign_group_permission(sender, apps, **kwargs):
    Group = apps.get_model('auth', 'Group')
    Permission = apps.get_model('auth', 'Permission')
    display_role = apps.get_model('account', 'display_role')
    partner = apps.get_model('partner', 'partner')

    def permission_id_from_codename(codename):
        return Permission.objects.get(codename=codename)

    # Loop through default group setting
    for group, permission_codenames in settings.DEFAULT_GROUPS_AND_PERMISSIONS.items():
        # Get group object from group name
        group_object, _ = Group.objects.get_or_create(name=group)
        # Get permission ids from codenames
        permission_ids = map(permission_id_from_codename, permission_codenames)
        # * Sync group permission with setting
        group_object.permissions.set(permission_ids)
        # * Init display role if not exists
        if partner.objects.filter(id=settings.PARTNER_ID).exists():
            display_role.objects.get_or_create(role=group_object, partner_id=settings.PARTNER_ID, deletable=False)
        else:
            # Partner doesn't exist, log a message and skip display role creation
            print("Partner with ID", settings.PARTNER_ID, "does not exist. Skipping display role creation.")


class AuthenticationConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'authentication'

    def ready(self):
        post_migrate.connect(assign_group_permission, sender=self)
