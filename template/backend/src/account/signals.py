from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from account.models import User
from django.contrib.auth.models import Group

@receiver(pre_save, sender=User)
def User_pre_save(sender, instance, **kwargs):
    try:
        # Retrieve the old instance from the database
        old_instance = User.objects.get(pk=instance.pk)
        
        # Compare old attribute values with new ones
        if old_instance.role != instance.role:
            # The 'role' attribute has changed
            instance.is_role_changed = True
            instance.old_role_id = old_instance.role.id
        else:
            instance.is_role_changed = False
            instance.old_role_id = None
    except User.DoesNotExist:
        # This is a new user being created, no old instance exists
        instance.is_role_changed = False

@receiver(post_save, sender=User)
def User_post_save(sender, instance, created, **kwargs):
    group = Group.objects.get(pk=instance.role.id)

    if created:
        # This code will execute when a new row is added
        instance.groups.add(instance.role)
        instance.user_permissions.add(*group.permissions.all())

    elif not created and instance.is_role_changed:
        # This code will execute when an existing user's 'role' attribute is updated
        # Group Issue: if group change
        old_group = Group.objects.get(pk=instance.old_role_id)
        instance.groups.remove(old_group)
        instance.user_permissions.remove(*old_group.permissions.all())

        instance.groups.add(group)
        instance.user_permissions.add(*group.permissions.all())