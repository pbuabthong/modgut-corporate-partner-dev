from django.db import models
# Create your models here.

class test_order(models.Model):
    GSC_STATUS_CHOICES = [
        ('Received to Lab', 'Received to Lab'),
        ('Extracted DNA', 'Extracted DNA'),
        ('GSC: Poor Quali', 'GSC: Poor DNA Quality'),
        ('GSC: Poor Amp', 'GSC: Poor DNA Amplification'),
        ('GSC: Poor Seq', 'GSC: Poor DNA Sequencing'),
        ('Sequenced', 'Sequenced'),
        ('Request Re-sequencing', 'Request Re-sequencing'),
        ('Request Re-preparation', 'Request Re-preparation'),
        ('Ack GSC: Re-prep', 'Acknowledged by GSC: Request Re-preparation'),
        ('Ack GSC: Re-seq', 'Acknowledged by GSC: Request Re-sequencing'),
        ('Ack MSci: Poor Quali', 'Acknowledged by Modgut Scientist: Poor DNA Quality'),
        ('Ack MSci: Poor Amp', 'Acknowledged by Modgut Scientist: Poor DNA Amplification'),
        ('Ack MSci: Poor Seq', 'Acknowledged by Modgut Scientist: Poor DNA Sequencing'),
        ('Lost by GSC', 'Lost by GSC'),
        ('Ack MSci: Lost by GSC', 'Acknowledged by Modgut Scientist: Lost by GSC'),
    ]

    # Choices to stored in database (Key, Readable)
    MODGUT_STATUS_CHOICES = [
        ('Received to Lab', 'Received to Lab'),
        ('Extracted DNA', 'Extracted DNA'),
        ('GSC: Poor Quali', 'GSC: Poor DNA Quality'),
        ('GSC: Poor Amp', 'GSC: Poor DNA Amplification'),
        ('GSC: Poor Seq', 'GSC: Poor DNA Sequencing'),
        ('Sequenced', 'Sequenced'),
        ('Downloaded Manifest', 'Downloaded Manifest/Analyze Microbiome'),
        ('Request Re-sequencing', 'Request Re-sequencing'),
        ('Request Re-preparation', 'Request Re-preparation'),
        ('Scientist Review Pending', 'MG-Scientist Review Pending'),
        ('Doctor Review Pending', 'MG-Doctor Review Pending'),
        ('Head Review Pending', 'Head Review Pending'),
        ('Need Doctor to Revise', 'Need Doctor to Revise'),
        ('Not Show Report', 'Not Show Successful Report'),
        ('Successful Report', 'Successful Report'),
        ('Show Report & To See Doc', 'Show Report & To See Doctor'),
        ('Scheduled to See Doc', 'Scheduled to See Doctor'),
        ('Closed and Saw Doc', 'Closed and Saw Doctor'),
        ('Need Scientist to Revise', 'Need Scientist to Revise'),
        ('Ack MSci: Poor Quali', 'Acknowledged by Modgut Scientist: Poor DNA Quality'),
        ('Ack MSci: Poor Amp', 'Acknowledged by Modgut Scientist: Poor DNA Amplification'),
        ('Ack MSci: Poor Seq', 'Acknowledged by Modgut Scientist: Poor DNA Sequencing'),
        ('Inf MOff: Poor Quali', 'Inform Modgut Office: Poor DNA Quality'),
        ('Inf MOff: Poor Amp', 'Inform Modgut Office: Poor DNA Amplification'),
        ('Inf MOff: Poor Seq', 'Inform Modgut Office: Poor DNA Sequencing'),
        ('Ack MOff: Poor Quali', 'Acknowledged by Modgut Office: Poor DNA Quality'),
        ('Ack MOff: Poor Amp', 'Acknowledged by Modgut Office: Poor DNA Amplification'),
        ('Ack MOff: Poor Seq', 'Acknowledged by Modgut Office: Poor DNA Sequencing'),
        ('CF: New Offer & Inf Clt', 'Make New Offer and Inform Client to Collect New Sample'),
        ('CF: Paid & Plc Order', 'Receive Payment and Place Replacement Order'),
        ('CF: Closed w Unsuccess', 'Closed with Unsuccessful Service'),
        ('PF: Inf Clt to Col Samp', 'Inform Client to Collect New Sample'),
        ('PF: Plc Replc Order', 'Place Replacement Order'),
        ('Create Replcement', 'Create Replacement'),
        ('Closed w Send Replc', 'Closed with Sending Replacement'),
        ('Closed with Refund', 'Closed with Refund'),
        ('Lost by GSC', 'Lost by GSC'),
        ('Ack MSci: Lost by GSC', 'Acknowledged by Modgut Scientist: Lost by GSC'),
        ('Inf MOff: Lost by GSC', 'Inform Modgut Office: Lost by GSC'),
        ('Ack MOff: Lost by GSC', 'Acknowledged by Modgut Office: Lost by GSC'),
        ('Ack GSC: Re-prep', 'Acknowledged by GSC: Request Re-preparation'),
        ('Ack GSC: Re-seq', 'Acknowledged by GSC: Request Re-sequencing'),
        ('Ack Doc: Need to Revise', 'Acknowledged by Doctor: Need Doctor to Revise'),
        ('Ack MSci: Need to Revise', 'Acknowledged by Modgut Scientist: Need Scientist to Revise'),
    ]

    class Meta:
        managed = False

    order_id = models.CharField(max_length=20 ,primary_key=True)
    test_kit_code = models.CharField(max_length=19)
    received_date = models.DateTimeField(auto_now_add=True)
    gen_report_date = models.DateField(null=True)
    mg_status = models.CharField(max_length=24)
    gsc_cust_id = models.CharField(max_length=8, null=True)
    lab_test_id = models.IntegerField()
    receive2lab_by =  models.CharField(max_length=300)
    test_package = models.CharField(max_length=3, null=True)
    gsc_status = models.CharField(max_length=24)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    see_doctor_datetime = models.DateTimeField(null=True)
    send_report2partner_date = models.DateField(null=True)
    show_report2partner_date = models.DateField(null=True)
    show_report2partner_doctor_date = models.DateField(null=True)
    cs_approve_by = models.CharField(max_length=300, null=True)
    cs_approve_date = models.DateField(null=True)
    cs_reject_date = models.DateField(null=True)