from django.db import models

class questionnaire_v2(models.Model):
    # Section 1
    q1_1 = models.CharField(max_length=100, null=True)
    q1_2 = models.CharField(max_length=100, null=True) #q2_1 (v1.5)
    q1_3 = models.CharField(max_length=100, null=True) #q2_2 (v1.5)
    q1_4 = models.CharField(max_length=100, null=True) #q2_3 (v1.5)
    q1_5 = models.CharField(max_length=100, null=True) #q2_4 (v1.5)
    q1_6 = models.CharField(max_length=100, null=True) #q4_1 (v1.5)
    q1_7 = models.TextField(null=True) #q4_2 (v1.5)
    q1_8 = models.TextField(null=True) #q3_1 (v1.5)
    q1_9 = models.TextField(null=True) #q3_2 (v1.5)
    q1_10 = models.TextField(null=True) #q3_3 (v1.5)
    
    # Section 2
    q2_1 = models.CharField(max_length=100, null=True) #q5_1
    q2_2 = models.CharField(max_length=100, null=True) #q5_2
    q2_3 = models.CharField(max_length=100, null=True) #q5_3
    q2_4 = models.CharField(max_length=100, null=True) #q6_1
    q2_5 = models.CharField(max_length=100, null=True) #q6_2

    # Section 3
    q3_1 = models.CharField(max_length=100, null=True) #q11_1
    q3_2 = models.CharField(max_length=100, null=True) #q11_2
    q3_3 = models.CharField(max_length=100, null=True) #q10_3
    q3_4 = models.CharField(max_length=100, null=True) #q10_1
    q3_5 = models.CharField(max_length=100, null=True) #q10_2
    q3_6 = models.CharField(max_length=100, null=True) #q7_1
    q3_7 = models.CharField(max_length=100, null=True) #q9_1
    q3_8 = models.CharField(max_length=100, null=True) #q8_1
    q3_9 = models.CharField(max_length=100, null=True) #q8_2

    start_qtn = models.DateTimeField(null=True)
    finish_p1 = models.DateTimeField(null=True)
    finish_p2 = models.DateTimeField(null=True)
    finish_p3 = models.DateTimeField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
