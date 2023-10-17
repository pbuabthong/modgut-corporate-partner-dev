from fpdf import fpdf
from pdfrw import PageMerge, PdfReader, PdfWriter
from django.conf import settings
from datetime import date, datetime
from app_utils.helpers import strip_whitespace
from app_utils.mapper_translator import mapper_thai_title_name
import os
PROJECT_DIR = settings.BASE_DIR
# Set pdf font path
fpdf.FPDF_FONT_DIR = os.path.join(PROJECT_DIR, "static/fonts")
def consent_adult_create_pdf(request, user_id, custom_user_obj, running_number, consent_date=date.today()):
    # check title
    if custom_user_obj.pref_lang == 'english':
        version = 'ENG01'
        template_file = 'static/consents/adult_eng.pdf'
        title_name = custom_user_obj.title
    else:
        version = 'TH01'
        template_file = 'static/consents/adult_th.pdf'
        title_name = mapper_thai_title_name(custom_user_obj.title)

    root_path = os.path.join(PROJECT_DIR, 'protected/client/u_{}/consent/'.format(format(user_id, '08d')))
    os.makedirs(root_path, exist_ok=True)

    # create pdf of text if we want to add
    pdf = PDF(orientation='P', unit='mm', format='A4')
    pdf.set_margins(0,0,0)
    pdf.set_auto_page_break( False, margin = 0.0)
    pdf.add_page()
    pdf.add_font('THSarabun', fname='THSarabun.ttf', uni=True)
    pdf.set_font('THSarabun', size=15)
    pdf.set_text_color(0, 0, 0)
    if custom_user_obj.pref_lang == 'thai':
        pdf.adult_name_th(title_name, strip_whitespace(custom_user_obj.first_name), strip_whitespace(custom_user_obj.middle_name), strip_whitespace(custom_user_obj.last_name))
        pdf.adult_card_number_th(strip_whitespace(custom_user_obj.identification_card_number))
        pdf.adult_date_th(consent_date.strftime("%d/%m/%Y"))
        pdf.add_page()
        pdf.adult_sign_th(title_name, strip_whitespace(custom_user_obj.first_name), strip_whitespace(custom_user_obj.middle_name), strip_whitespace(custom_user_obj.last_name))
    else:
        pdf.adult_name_eng(title_name, strip_whitespace(custom_user_obj.first_name), strip_whitespace(custom_user_obj.middle_name), strip_whitespace(custom_user_obj.last_name))
        pdf.adult_card_number_eng(strip_whitespace(custom_user_obj.identification_card_number))
        pdf.adult_date_eng(consent_date.strftime("%d/%m/%Y"))
        pdf.add_page()
        pdf.adult_sign_eng(title_name, strip_whitespace(custom_user_obj.first_name), strip_whitespace(custom_user_obj.middle_name), strip_whitespace(custom_user_obj.last_name))

    # merge pdf between template and add text pdf
    reader = PdfReader(fdata=bytes(pdf.output()))
    infile = PdfReader(os.path.join(PROJECT_DIR, template_file))
    writer = PdfWriter()
    writer.addpage(infile.pages[0])
    writer.addpage(infile.pages[1])
    PageMerge(writer.pagearray[0]).add(reader.pages[0]).render()
    PageMerge(writer.pagearray[1]).add(reader.pages[1]).render()
    real_path = 'u_{}/consent/{}_cfv{}_{}_{}.pdf'.format(format(user_id, '08d'), format(user_id, '08d'), version, consent_date.strftime("%d%m%Y"), running_number)
    writer.write(os.path.join(PROJECT_DIR ,'protected/client/u_{}/consent/{}_cfv{}_{}_{}.pdf'.format(format(user_id, '08d'), format(user_id, '08d'), version, consent_date.strftime("%d%m%Y"), running_number)))
    return real_path

class PDF(fpdf.FPDF):

    # adult thai
    def adult_date_th(self, date):
        self.set_xy(32, 36.5)
        self.cell(38,6, u'{}'.format(date),0,0, 'C')

    def adult_name_th(self, title, first_name, middle_name, last_name):
        self.set_xy(49, 47)
        self.cell(57,6, u'{} {} {} {}'.format(title, first_name, middle_name, last_name),0,0, 'C')

    def adult_sign_th(self, title, first_name, middle_name, last_name):
        self.set_xy(117.2, 90.5)
        self.cell(67,6, u'{} {} {} {}'.format(title, first_name, middle_name, last_name),0,0, 'C')

    def adult_card_number_th(self, id_card_number):
        self.set_xy(144.5, 47)
        self.cell(40,6, u'{}'.format(id_card_number),0,0, 'C')
    
    # adult english
    def adult_date_eng(self, date):
        self.set_xy(33, 46.5)
        self.cell(37,6, u'{}'.format(date),0,0, 'C')

    def adult_name_eng(self, title, first_name, middle_name, last_name):
        self.set_xy(46, 56.5)
        self.cell(136,6, u'{} {} {} {}'.format(title, first_name, middle_name, last_name),0,0, 'C')

    def adult_sign_eng(self, title, first_name, middle_name, last_name):
        self.set_xy(119, 145.5)
        self.cell(65,6, u'{} {} {} {}'.format(title, first_name, middle_name, last_name),0,0, 'C')

    def adult_card_number_eng(self, id_card_number):
        self.set_xy(85, 63.5)
        self.cell(98,6, u'{}'.format(id_card_number),0,0, 'C')

    # kid

    # new template thai
    def kid_date_th(self, date):
        self.set_xy(131, 45.5)
        self.cell(54,6, u'{}'.format(date),0,0, 'C')

    def kid_parent_name_th(self, title, first_name, middle_name, last_name):
        self.set_xy(49, 55)
        self.cell(133,6, u'{} {} {} {}'.format(title, first_name, middle_name, last_name),0,0, 'C')

    def kid_address_th(self, address):
        self.set_xy(47, 64.5)
        self.cell(136,6, u'{}'.format(address),0,0, 'C')

    def kid_address2_th(self, city, county, state, zip_code, nation):
        self.set_xy(61, 73.4)
        self.cell(45,6, u'{}'.format(city),0,0, 'C')
        self.set_xy(134, 73.4)
        self.cell(50,6, u'{}'.format(county),0,0, 'C')
        self.set_xy(51, 83.1)
        self.cell(58,6, u'{}'.format(state),0,0, 'C')
        self.set_xy(128, 83)
        self.cell(54,6, u'{}'.format(zip_code),0,0, 'C')
        self.set_xy(51, 92.2)
        self.cell(58,6, u'{}'.format(nation),0,0, 'C')

    def kid_name_th(self, title, first_name, middle_name, last_name):
        self.set_xy(91.5, 107.7)
        self.cell(93,6, u'{} {} {} {}'.format(title, first_name, middle_name, last_name),0,0, 'C')

    def kid_card_number_th(self, id_card_number):
        self.set_xy(128.5, 114.5)
        self.cell(57,6, u'{}'.format(id_card_number),0,0, 'C')

    def kid_sign_th(self, title, first_name, middle_name, last_name):
        self.set_xy(101, 158.3)
        self.cell(83,6, u'{} {} {} {}'.format(title, first_name, middle_name, last_name),0,0, 'C')

    # new template english
    def kid_date_eng(self, date):
        self.set_xy(147, 58)
        self.cell(38,6, u'{}'.format(date),0,0, 'C')

    def kid_parent_name_eng(self, title, first_name, middle_name, last_name):
        self.set_xy(45, 68.5)
        self.cell(138,6, u'{} {} {} {}'.format(title, first_name, middle_name, last_name),0,0, 'C')

    def kid_address_eng(self, address):
        self.set_xy(48, 78.5)
        self.cell(136,6, u'{}'.format(address),0,0, 'C')

    def kid_address2_eng(self, city, county, state, zip_code, nation):
        self.set_xy(32.5, 88.7)
        self.cell(72,6, u'{}'.format(city),0,0, 'C')
        self.set_xy(118, 88.7)
        self.cell(65,6, u'{}'.format(county),0,0, 'C')
        self.set_xy(34, 99.5)
        self.cell(69,6, u'{}'.format(state),0,0, 'C')
        self.set_xy(121, 99.5)
        self.cell(61.5,6, u'{}'.format(zip_code),0,0, 'C')
        self.set_xy(39, 109.5)
        self.cell(65,6, u'{}'.format(nation),0,0, 'C')

    def kid_name_eng(self, title, first_name, middle_name, last_name):
        self.set_xy(26, 130)
        self.cell(158,6, u'{} {} {} {}'.format(title, first_name, middle_name, last_name),0,0, 'C')

    def kid_card_number_eng(self, id_card_number):
        self.set_xy(93, 140.5)
        self.cell(89,6, u'{}'.format(id_card_number),0,0, 'C')

    def kid_sign_eng(self, title, first_name, middle_name, last_name):
        self.set_xy(112, 63.5)
        self.cell(71,6, u'{} {} {} {}'.format(title, first_name, middle_name, last_name),0,0, 'C')
