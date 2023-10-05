from django.db import models

class customer(models.Model):
    class Meta:
        db_table = "account_user"
        managed = False

    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True)
    first_name = models.CharField('first_name', max_length=150, blank=True)
    middle_name = models.CharField('middle_name', max_length=150, blank=True)
    last_name = models.CharField('last_name', max_length=150, blank=True)

    # draft
    date_joined = models.DateTimeField()