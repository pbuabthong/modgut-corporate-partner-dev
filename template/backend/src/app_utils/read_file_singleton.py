import pandas as pd
import os
from django.conf import settings

class EmailTemplate:

    EMAIL_TEMPLATE_FILE = settings.EMAIL_TEMPLATE_FILE
    instance = None
    email_df = None

    @staticmethod
    def getInstance():
        """Static Access Method"""
        if EmailTemplate.instance is None:
            EmailTemplate()
        return EmailTemplate.instance

    def __init__(self):
        """virtual private constructor"""
        if EmailTemplate.instance is not None:
            raise Exception ("This class is a singleton class!")
        else:
            EmailTemplate.instance = self
            self.email_df = pd.read_csv(self.EMAIL_TEMPLATE_FILE)

    def get_email_series(self, id):
        return self.email_df[self.email_df['id'] == id]

class PartnerEmailTemplate:

    EMAIL_PARTNER_TEMPLATE_FILE = os.path.join(settings.BASE_DIR, settings.EMAIL_PARTNER_TEMPLATE_FILE)
    instance = None
    email_df = None

    @staticmethod
    def getInstance():
        """Static Access Method"""
        if PartnerEmailTemplate.instance is None:
            PartnerEmailTemplate()
        return PartnerEmailTemplate.instance

    def __init__(self):
        """virtual private constructor"""
        if PartnerEmailTemplate.instance is not None:
            raise Exception ("This class is a singleton class !")
        else:
            PartnerEmailTemplate.instance = self
            self.email_df = pd.read_csv(self.EMAIL_PARTNER_TEMPLATE_FILE, encoding='iso-8859-11')

    def get_email_series(self, id):
        # return 'TODO: implement content creation here.'
        return self.email_df[self.email_df['id'] == id]
