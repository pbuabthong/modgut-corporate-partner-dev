"""
Version 2
Based on Django Notifications HQ
"""

from account.models import User

from notifications.signals import notify

import json
import logging

logging = logging.getLogger(__name__)

NOTIFICATION_TEMPLATE = None


def get_notification_template():
    """
    Load the notification template from the file.
    """
    global NOTIFICATION_TEMPLATE
    if not NOTIFICATION_TEMPLATE:
        with open("static/asset/notification_template.json") as f:
            NOTIFICATION_TEMPLATE = json.load(f)

    return NOTIFICATION_TEMPLATE


def notify_users(sender, recipients, message_key, vars=[]):
    """
    Send a notification to a recipient.
    @param sender: The user that is sending the notification.
    @param recipient: The user that will receive the notification.
    @param message: The message to be sent.
    """

    # Get the message from the message key
    messages = get_notification_template()
    message = messages[message_key]

    # Convert the message to a string
    message = str(message)

    # Replace the variables in the message ({index} -> var)
    for index, var in enumerate(vars):
        message = message.replace(f"{{{index}}}", var)

    # Send the notification
    for recipient_id in recipients:
        recipient = User.objects.get(id=recipient_id)
        notify.send(
            sender=sender,
            recipient=recipient,
            verb=message,
            public=False,
        )
        logging.info(
            f"Notification sent to account_user({recipient.id}): {message_key}"
        )
