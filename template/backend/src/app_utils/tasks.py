from celery import Celery
import os
import environ
from pathlib import Path

# Set the default Django settings module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'modgut_customer.settings')
environ.Env.read_env(os.path.join(Path(__file__).resolve().parent.parent,'.env'))

from django.conf import settings

app = Celery('tasks')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks(lambda: settings.INSTALLED_APPS)
