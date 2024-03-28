from django.db import models
import string, secrets

class Urls(models.Model):
    key = models.CharField(max_length=4, unique=True)
    secret_key = models.CharField(max_length=8)
    target_url = models.URLField(max_length=255)
    is_active = models.BooleanField(default=True)
    clicks = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def create_random_key(self, length: int = 4) -> str:
        chars = string.ascii_uppercase + string.digits + string.ascii_lowercase
        return "".join(secrets.choice(chars) for _ in range(length))

    def create_unique_random_key(self, length: int = 4):
        key = self.create_random_key(length)
        if length == 4:
            while len(Urls.objects.filter(key=key, is_active=True)):
                key = self.create_random_key(length)
        elif length == 8:
            while len(Urls.objects.filter(secret_key=key, is_active=True)):
                key = self.create_random_key(length)
        return key

    def create_db_url(self, url):
        self.key = self.create_unique_random_key()
        self.secret_key = self.create_unique_random_key(length=8)
        self.target_url = url
        self.save()
        return self.key
