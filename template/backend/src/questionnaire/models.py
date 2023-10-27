from django.db import models

class questionnaire_v2(models.Model):
    # Section 1
    q1_1 = models.CharField(max_length=100, null=True)
    q1_2 = models.CharField(max_length=100, null=True)
    q1_3 = models.CharField(max_length=100, null=True)
    q1_4 = models.CharField(max_length=100, null=True)
    q1_5 = models.CharField(max_length=100, null=True)
    q1_6 = models.CharField(max_length=100, null=True)
    q1_7 = models.TextField(null=True)
    q1_8 = models.TextField(null=True)
    q1_9 = models.TextField(null=True)
    q1_10 = models.TextField(null=True)
    
    # Section 2
    q2_1 = models.CharField(max_length=100, null=True)
    q2_2 = models.CharField(max_length=100, null=True)
    q2_3 = models.CharField(max_length=100, null=True)
    q2_4 = models.CharField(max_length=100, null=True)
    q2_5 = models.CharField(max_length=100, null=True)

    # Section 3
    q3_1 = models.CharField(max_length=100, null=True)
    q3_2 = models.CharField(max_length=100, null=True)
    q3_3 = models.CharField(max_length=100, null=True)
    q3_4 = models.CharField(max_length=100, null=True)
    q3_5 = models.CharField(max_length=100, null=True)
    q3_6 = models.CharField(max_length=100, null=True)
    q3_7 = models.CharField(max_length=100, null=True)
    q3_8 = models.CharField(max_length=100, null=True)
    q3_9 = models.CharField(max_length=100, null=True)

    start_qtn = models.DateTimeField(null=True)
    finish_p1 = models.DateTimeField(null=True)
    finish_p2 = models.DateTimeField(null=True)
    finish_p3 = models.DateTimeField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
