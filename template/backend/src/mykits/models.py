from django.db import models
from questionnaire.models import questionnaire_v2
from user_profile.models import custom_user
from consents.models import consent


def get_default_underlying_diseases():
    return {
        "โรคเบาหวาน": False,  # 'โรคเบาหวาน': 'Type 2 Diabetes',
        "ภาวะไขมันพอกตับ": False,  # 'ภาวะไขมันพอกตับ': 'Non-Alcoholic Fatty Liver Disease (NAFLD)',
        "ภาวะความดันโลหิตสูง": False,  # 'ภาวะความดันโลหิตสูง': 'Hypertension',
        "ภาวะไขมันในเลือดสูง": False,  # 'ภาวะไขมันในเลือดสูง': 'Hyperlipidemia',
        "ภาวะหลอดเลือดแข็ง": False,  # 'ภาวะหลอดเลือดแข็ง': 'Arteriosclerosis',
        "ภาวะหลอดเลือดมีลิ่มเลือด": False,  # 'ภาวะหลอดเลือดมีลิ่มเลือด': 'Venous Thrombosis',
        "โรคหลอดเลือดสมอง": False,  # 'โรคหลอดเลือดสมอง': 'Cerebrovascular Disease',
        "โรคตับแข็ง": False,  # 'โรคตับแข็ง': 'Cirrhosis',
        "โรคซึมเศร้า": False,  # 'โรคซึมเศร้า': 'Depressive Mood Disorder',
        "โรควิตกกังวล": False,  # 'โรควิตกกังวล': 'Anxiety Disorder',
        "โรคไบโพล่าร์": False,  # 'โรคไบโพล่าร์': 'Bipolar Disorder',
        "โรคลำไส้แปรปรวน (IBS)": False,  # 'โรคลำไส้แปรปรวน (IBS)': 'Irritable Bowel Syndrome (IBS)',
        "โรคลำไส้อักเสบเรื้อรัง (IBD)": False,  # 'โรคลำไส้อักเสบเรื้อรัง (IBD)': 'Inflammatory Bowel Disease (IBD)',
        "โรคแผลในกระเพาะอาหาร": False,  # 'โรคแผลในกระเพาะอาหาร': 'Peptic Ulcer',
        "โรคกระเพาะอาหารแปรปรวน (FD)": False,  # 'โรคกระเพาะอาหารแปรปรวน (FD)': 'Functional Dyspepsia (FD)',
        "โรคมะเร็งลำไส้ใหญ่ (CRC)": False,  # 'โรคมะเร็งลำไส้ใหญ่ (CRC)': 'Colorectal Cancer (CRC)',
    }


def get_default_abnormalities():
    return {
        "ปวดหัว": False,  # 'ปวดหัว': 'headache',
        "ท้องอืดท้องเฟ้อ": False,  # 'ท้องอืดท้องเฟ้อ': 'bloating and flatulence',
        "ท้องเสีย": False,  # 'ท้องเสีย': 'diarrhea',
        "ท้องผูก": False,  # 'ท้องผูก': 'constipation',
        "เหนื่อยและไม่มีแรงบ่อย ๆ": False,  # 'เหนื่อยและไม่มีแรงบ่อย ๆ': 'chronic fatigue syndrome',
        "ผื่นแพ้": False,  # 'ผื่นแพ้': 'allergic rash',
        "ภูมิแพ้": False,  # 'ภูมิแพ้': 'allergy',
        "กรดไหลย้อน": False,  # 'กรดไหลย้อน': 'acid reflux',
        "นอนหลับไม่สนิท": False,  # 'นอนหลับไม่สนิท': 'poor sleep',
        "นอนกรน": False,  # 'นอนกรน': 'snoring',
        "ปวดเมื่อยกล้ามเนื้อ": False,  # 'ปวดเมื่อยกล้ามเนื้อ': 'muscle aches',
        "ไมเกรน": False,  # 'ไมเกรน': 'migraine',
        "ซึมเศร้า": False,  # 'ซึมเศร้า': 'depression',
    }


STATUS_CHOICES = [
    ("PREP", "Preparation"),
    ("SAMP", "Collected Sample"),
    ("DLVR", "Delivered"),
    ("Received to Lab", "Received to Lab"),
    ("In Process of Analysis", "In Process of Analysis"),
    ("Finished Analysis - Report Pending", "Finished Analysis - Report Pending"),
    ("Complete Order", "Complete Order"),
    ("Successful Report", "Successful Report"),
    ("Successful Report & To See Doctor", "Successful Report & To See Doctor"),
    ("Consulted Doctor", "Consulted Doctor"),
    ("Make Offer to Re-collect", "Make Offer and Inform Client to Collect New Sample"),
    ("Wait to New Samp Collect", "Wait to Collect New Sample"),
    ("Closed", "Closed"),
    ("Paid & Place Replc Order", "Receive Payment and Place Replacement Order"),
    ("Place Replacement Order", "Place Replacement Order"),
    ("Prepare Replacement", "Prepare Replacement"),
    ("Closed w Send Replc", "Closed with Sending Replacement"),
    ("Closed with Refund", "Closed with Refund"),
    ("Canceled", "Canceled"),
]

PARTNER_REPORT_STATUS_CHOICES = [
    ("Complete Order", "Complete Order"),
    ("Successful Report", "Successful Report"),
    ("Partner Approved Report", "Partner Approved Report"),
]

PACKAGE_CHOICES = (
    ("P1", "Gut Health"),
    ("P2", "Total Health"),
    ("P3", "Total Health Plus"),
    ("P4", "Kid's Total Health"),
    ("PX1", "Absolute Health"),
    ("PX2", "Premium Absolute Health"),
    ("P3*", "Total Health Plus Other Doctor"),
    ("P1+", "Gut Health Plus Doctor"),
    ("P2+", "Total Health Plus Doctor"),
)

TITLE_NAME_CHOICES = (
    ("Mr.", "นาย"),
    ("Mrs.", "นาง"),
    ("Ms.", "นางสาว"),
    ("Master", "เด็กชาย"),
    ("Miss", "เด็กหญิง"),
)


class lab_test(models.Model):

    tube_id = models.CharField(max_length=16)
    hash_code = models.CharField(max_length=19)
    test_package = models.CharField(max_length=3, choices=PACKAGE_CHOICES, null=True)

    # Status
    status = models.CharField(max_length=64, choices=STATUS_CHOICES, default="PREP")
    partner_report_status = models.CharField(
        max_length=64, choices=PARTNER_REPORT_STATUS_CHOICES, null=True
    )

    # Date
    exp_date = models.DateField(null=True)
    last_sample_collect_allow_date = models.DateField(null=True)
    register_date = models.DateField(null=True)
    collect_date = models.DateField(null=True)

    questionnaire_v2 = models.ForeignKey(
        questionnaire_v2, on_delete=models.CASCADE, default=None, null=True
    )
    custom_user = models.ForeignKey(custom_user, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    nationality = models.CharField(max_length=15, null=True)
    pref_lang = models.CharField(max_length=15, null=True)
    title = models.CharField(max_length=15, choices=TITLE_NAME_CHOICES, null=True)
    first_name = models.CharField(max_length=50, null=True)
    middle_name = models.CharField(max_length=50, null=True)
    last_name = models.CharField(max_length=50, null=True)
    dob = models.DateField(null=True)
    age = models.IntegerField(null=True)
    gender = models.CharField(max_length=6, null=True)
    religion = models.CharField(max_length=30, null=True)
    bmi = models.FloatField(null=True)
    weight = models.FloatField(null=True)
    height = models.FloatField(null=True)
    mobile = models.CharField(max_length=15, null=True)
    inter_call_code = models.CharField(max_length=30, null=True)
    address = models.CharField(max_length=255, null=True)
    sub_district = models.CharField(max_length=50, null=True)
    district = models.CharField(max_length=50, null=True)
    province = models.CharField(max_length=50, null=True)
    country = models.CharField(max_length=50, null=True)
    zip_code = models.CharField(max_length=15, null=True)
    city = models.CharField(max_length=30, null=True)
    county = models.CharField(max_length=30, null=True)
    loc_state = models.CharField(max_length=30, null=True)
    finished_questionnaire = models.BooleanField(default=False)
    identification_card_number = models.CharField(max_length=20, null=True)
    is_collect_date_noti_showed = models.BooleanField(default=False)
    consent = models.ForeignKey(consent, on_delete=models.CASCADE, null=True)
    is_five_date_dietary_filled = models.BooleanField(default=False)
    recent_residential_country = models.CharField(max_length=50, null=True)

    allow_notify_subject = models.BooleanField(null=True)
    delayed_day2notify_subject = models.IntegerField(default=0, null=True)
    
    # Research Data
    research_label = models.CharField(max_length=100, null=True)
    research_note = models.TextField(null=True)
    research_report_status = models.CharField(max_length=24, null=True)

    # Health Data
    have_underlying_disease = models.BooleanField(default=False, null=True)
    have_abnormality = models.BooleanField(default=False, null=True)
    underlying_diseases = models.JSONField(default=get_default_underlying_diseases)
    other_underlying_diseases = models.TextField(default=None, null=True)
    abnormalities = models.JSONField(default=get_default_abnormalities)
    other_abnormalities = models.TextField(default=None, null=True)

    # Corporate
    lab_number = models.CharField(max_length=32, null=True)
    partner_id = models.IntegerField(null=True)
    affiliate_id = models.CharField(max_length=24, null=True)
    doctor_partner_id = models.CharField(max_length=24, null=True)
    
