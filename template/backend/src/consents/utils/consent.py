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


def consent_adult_create_pdf(
    request,
    user_id,
    custom_user_obj,
    running_number,
    consent_date=date.today(),
    version=None,
):
    if version is None:
        # First Time Consent
        version = "ENG02" if custom_user_obj.pref_lang == "english" else "TH02"
    # dynamic version and language
    format_lang, format_version = version[:-2].lower(), int(version[-2:])
    template_file = f"static/consents/v{format_version}/adult_{format_lang}.pdf"
    title_name = (
        custom_user_obj.title
        if format_lang == "eng"
        else mapper_thai_title_name(custom_user_obj.title)
    )

    # create folder deployment/{}/consent/
    root_path = os.path.join(
        PROJECT_DIR, "protected/client/u_{}/consent/".format(format(user_id, "08d"))
    )
    os.makedirs(root_path, exist_ok=True)

    # create pdf of text if we want to add
    pdf = PDF(version=version)
    pdf.set_margins(0, 0, 0)
    pdf.set_auto_page_break(False, margin=0.0)
    pdf.add_page()
    pdf.add_font("THSarabun", fname="THSarabun.ttf", uni=True)
    pdf.set_font("THSarabun", size=15)
    pdf.set_text_color(0, 0, 0)

    if format_lang == "th":
        pdf.adult_date_th(consent_date.strftime("%d/%m/%Y"))
        pdf.adult_name_th(
            title_name,
            strip_whitespace(custom_user_obj.first_name),
            strip_whitespace(custom_user_obj.middle_name),
            strip_whitespace(custom_user_obj.last_name),
        )
        pdf.adult_card_number_th(
            strip_whitespace(custom_user_obj.identification_card_number)
        )
        pdf.add_page()
        pdf.adult_sign_th(
            title_name,
            strip_whitespace(custom_user_obj.first_name),
            strip_whitespace(custom_user_obj.middle_name),
            strip_whitespace(custom_user_obj.last_name),
        )
    elif format_lang == "eng":
        pdf.adult_date_eng(consent_date.strftime("%d/%m/%Y"))
        pdf.adult_name_eng(
            title_name,
            strip_whitespace(custom_user_obj.first_name),
            strip_whitespace(custom_user_obj.middle_name),
            strip_whitespace(custom_user_obj.last_name),
        )
        pdf.adult_card_number_eng(
            strip_whitespace(custom_user_obj.identification_card_number)
        )
        pdf.add_page()
        pdf.adult_sign_eng(
            title_name,
            strip_whitespace(custom_user_obj.first_name),
            strip_whitespace(custom_user_obj.middle_name),
            strip_whitespace(custom_user_obj.last_name),
        )

    # merge pdf between template and add text pdf
    reader = PdfReader(fdata=bytes(pdf.output()))
    infile = PdfReader(os.path.join(PROJECT_DIR, template_file))
    writer = PdfWriter()
    writer.addpage(infile.pages[0])
    writer.addpage(infile.pages[1])
    PageMerge(writer.pagearray[0]).add(reader.pages[0]).render()
    PageMerge(writer.pagearray[1]).add(reader.pages[1]).render()
    real_path = "u_{}/consent/{}_cfv{}_{}_{}.pdf".format(
        format(user_id, "08d"),
        format(user_id, "08d"),
        version,
        consent_date.strftime("%d%m%Y"),
        running_number,
    )
    writer.write(
        os.path.join(
            PROJECT_DIR,
            "protected/client/u_{}/consent/{}_cfv{}_{}_{}.pdf".format(
                format(user_id, "08d"),
                format(user_id, "08d"),
                version,
                consent_date.strftime("%d%m%Y"),
                running_number,
            ),
        )
    )
    return real_path

def consent_kid_create_pdf(request, user_id, children_obj,address_obj, parent_obj, running_number, consent_date=date.today(), version=None):
    if version is None:
        # First Time Consent
        version = 'ENG02' if children_obj.pref_lang == 'english' else 'TH02'
    # dynamic version and language
    format_lang, format_version = version[:-2].lower(), int(version[-2:])
    template_file = f'static/consents/v{format_version}/minor_{format_lang}.pdf'
    title_name_me = parent_obj.title if format_lang == 'eng' else mapper_thai_title_name(parent_obj.title)
    title_name_kid = children_obj.title if format_lang == 'eng' else mapper_thai_title_name(children_obj.title)

    # create folder deployment/{}/consent/
    root_path = os.path.join(PROJECT_DIR, 'protected/client/u_{}/consent/'.format(format(user_id, '08d')))
    os.makedirs(root_path, exist_ok=True)

    # create pdf of text if we want to add
    pdf = PDF(version=version)
    pdf.set_margins(0,0,0)
    pdf.set_auto_page_break( False, margin = 0.0)
    pdf.add_page()
    pdf.add_font('THSarabun', fname='THSarabun.ttf', uni=True)
    pdf.set_font('THSarabun', size=16)
    pdf.set_text_color(0, 0, 0)

    if format_lang == 'th':
        if format_version == 1:
            pdf.kid_address_th(strip_whitespace(address_obj.address))
            # Thai Address
            if address_obj.sub_district != '':
                pdf.kid_address2_th(strip_whitespace(address_obj.sub_district), strip_whitespace(address_obj.district), strip_whitespace(address_obj.province), strip_whitespace(address_obj.zip_code), strip_whitespace('ไทย'))
            # Other Address
            else:
                pdf.kid_address2_th(strip_whitespace(address_obj.city), strip_whitespace(address_obj.county), strip_whitespace(address_obj.loc_state), strip_whitespace(address_obj.zip_code), strip_whitespace(address_obj.country))
        elif format_version == 2:
            pdf.kid_birthdate_th(children_obj.dob.strftime("%d/%m/%Y"))
        pdf.kid_date_th(consent_date.strftime("%d/%m/%Y"))
        pdf.kid_parent_name_th(title_name_me, strip_whitespace(parent_obj.first_name), strip_whitespace(parent_obj.middle_name), strip_whitespace(parent_obj.last_name))
        pdf.kid_name_th(title_name_kid, strip_whitespace(children_obj.first_name), strip_whitespace(children_obj.middle_name), strip_whitespace(children_obj.last_name))
        pdf.kid_card_number_th(strip_whitespace(children_obj.identification_card_number))
        pdf.add_page()
        pdf.kid_sign_th(title_name_me, strip_whitespace(parent_obj.first_name), strip_whitespace(parent_obj.middle_name), strip_whitespace(parent_obj.last_name))
        

    elif format_lang == 'eng':
        pdf.kid_date_eng(consent_date.strftime("%d/%m/%Y"))
        pdf.kid_parent_name_eng(title_name_me, strip_whitespace(parent_obj.first_name), strip_whitespace(parent_obj.middle_name), strip_whitespace(parent_obj.last_name))
        pdf.kid_name_eng(title_name_kid, strip_whitespace(children_obj.first_name), strip_whitespace(children_obj.middle_name), strip_whitespace(children_obj.last_name))
        pdf.kid_card_number_eng(strip_whitespace(parent_obj.identification_card_number))
        if format_version == 2:
            pdf.kid_birthdate_eng(children_obj.dob.strftime("%d/%m/%Y"))
        elif format_version == 1:
            pdf.kid_address_eng(strip_whitespace(address_obj.address))
            # Thai Address
            if address_obj.sub_district != '':
                pdf.kid_address2_eng(strip_whitespace(address_obj.sub_district), strip_whitespace(address_obj.district), strip_whitespace(address_obj.province), strip_whitespace(address_obj.zip_code), strip_whitespace('ไทย'))
            # Other Address
            else:
                pdf.kid_address2_eng(strip_whitespace(address_obj.city), strip_whitespace(address_obj.county), strip_whitespace(address_obj.loc_state), strip_whitespace(address_obj.zip_code), strip_whitespace(address_obj.country))
            pdf.add_page()
        pdf.add_page()
        pdf.kid_sign_eng(title_name_me, strip_whitespace(parent_obj.first_name), strip_whitespace(parent_obj.middle_name), strip_whitespace(parent_obj.last_name))

    # merge pdf between template and add text pdf
    reader = PdfReader(fdata=bytes(pdf.output()))
    infile = PdfReader(os.path.join(PROJECT_DIR , template_file))
    writer = PdfWriter()
    writer.addpage(infile.pages[0])
    writer.addpage(infile.pages[1])
    if version == 'ENG01':
        writer.addpage(infile.pages[2])
    PageMerge(writer.pagearray[0]).add(reader.pages[0]).render()
    PageMerge(writer.pagearray[1]).add(reader.pages[1]).render()
    if version == 'ENG01':
        PageMerge(writer.pagearray[2]).add(reader.pages[2]).render()
    real_path = 'u_{}/consent/{}_cfv{}_{}_{}.pdf'.format(format(user_id, '08d'), format(user_id, '08d'), version, consent_date.strftime("%d%m%Y"), running_number)
    writer.write(os.path.join(PROJECT_DIR ,'protected/client/u_{}/consent/{}_cfv{}_{}_{}.pdf'.format(format(user_id, '08d'), format(user_id, '08d'), version, consent_date.strftime("%d%m%Y"), running_number)))
    return real_path


class PDF(fpdf.FPDF):

    def __init__(self, version):
        super().__init__()
        self.orientation = "P"
        self.unit = "mm"
        self.format = "A4"
        self.version = version
        self.positions = {
            "TH01": {
                "adult": {
                    "date": (32, 36.5),
                    "name": (49, 47),
                    "sign": (117.2, 90.5),
                    "card_number": (144.5, 47),
                },
                "minor": {
                    "date": (131, 45.5),
                    "name": (91.5, 107.7),
                    "sign": (101, 158.3),
                    "card_number": (128.5, 114.5),
                    "parent_name": (49, 55),
                    "address": (47, 64.5),
                },
            },
            "ENG01": {
                "adult": {
                    "date": (33, 46.5),
                    "name": (46, 56.5),
                    "sign": (119, 145.5),
                    "card_number": (85, 63.5),
                },
                "minor": {
                    "date": (147, 58),
                    "name": (26, 130),
                    "sign": (112, 63.5),
                    "card_number": (93, 140.5),
                    "parent_name": (45, 68.5),
                    "address": (48, 78.5),
                },
            },
            "TH02": {
                "adult": {
                    "date": (135, 35.5),
                    "name": (45, 46),
                    "sign": (110, 120),
                    "card_number": (60, 56),
                },
                "minor": {
                    "date": (125, 34),
                    "name": (91.5, 59.5),
                    "sign": (100, 115),
                    "card_number": (47, 53),
                    "parent_name": (10, 43.5),
                    "birthdate": (30, 68.5),
                },
            },
            "ENG02": {
                "adult": {
                    "date": (130, 46.5),
                    "name": (25, 56),
                    "sign": (120, 145),
                    "card_number": (70, 65.5),
                },
                "minor": {
                    "date": (130, 51.5),
                    "name": (65, 74),
                    "sign": (118, 116.5),
                    "card_number": (50, 67.5),
                    "parent_name": (15, 61),
                    "birthdate": (35, 80.5),
                },
            },
        }

    def set_position(self, element):
        return self.positions[self.version][element]

    # adult thai
    def adult_date_th(self, date):
        x, y = self.set_position("adult")["date"]
        self.set_xy(x, y)
        self.cell(38, 6, "{}".format(date), 0, 0, "C")

    def adult_name_th(self, title, first_name, middle_name, last_name):
        x, y = self.set_position("adult")["name"]
        self.set_xy(x, y)
        self.cell(
            57,
            6,
            "{} {} {} {}".format(title, first_name, middle_name, last_name),
            0,
            0,
            "C",
        )

    def adult_sign_th(self, title, first_name, middle_name, last_name):
        x, y = self.set_position("adult")["sign"]
        self.set_xy(x, y)
        self.cell(
            67,
            6,
            "{} {} {} {}".format(title, first_name, middle_name, last_name),
            0,
            0,
            "C",
        )

    def adult_card_number_th(self, id_card_number):
        x, y = self.set_position("adult")["card_number"]
        self.set_xy(x, y)
        self.cell(40, 6, "{}".format(id_card_number), 0, 0, "C")

    # adult english
    def adult_date_eng(self, date):
        x, y = self.set_position("adult")["date"]
        self.set_xy(x, y)
        self.cell(37, 6, "{}".format(date), 0, 0, "C")

    def adult_name_eng(self, title, first_name, middle_name, last_name):
        x, y = self.set_position("adult")["name"]
        self.set_xy(x, y)
        self.cell(
            136,
            6,
            "{} {} {} {}".format(title, first_name, middle_name, last_name),
            0,
            0,
            "C",
        )

    def adult_sign_eng(self, title, first_name, middle_name, last_name):
        x, y = self.set_position("adult")["sign"]
        self.set_xy(x, y)
        self.cell(
            65,
            6,
            "{} {} {} {}".format(title, first_name, middle_name, last_name),
            0,
            0,
            "C",
        )

    def adult_card_number_eng(self, id_card_number):
        x, y = self.set_position("adult")["card_number"]
        self.set_xy(x, y)
        self.cell(98, 6, "{}".format(id_card_number), 0, 0, "C")

    # kid

    # new template thai
    def kid_date_th(self, date):
        x, y = self.set_position("minor")["date"]
        self.set_xy(x, y)
        self.cell(54, 6, "{}".format(date), 0, 0, "C")

    def kid_birthdate_th(self, birthdate):
        x, y = self.set_position("minor")["birthdate"]
        self.set_xy(x, y)
        self.cell(54, 6, "{}".format(birthdate), 0, 0, "C")

    def kid_parent_name_th(self, title, first_name, middle_name, last_name):
        x, y = self.set_position("minor")["parent_name"]
        self.set_xy(x, y)
        self.cell(
            133,
            6,
            "{} {} {} {}".format(title, first_name, middle_name, last_name),
            0,
            0,
            "C",
        )

    def kid_name_th(self, title, first_name, middle_name, last_name):
        x, y = self.set_position("minor")["name"]
        self.set_xy(x, y)
        self.cell(
            93,
            6,
            "{} {} {} {}".format(title, first_name, middle_name, last_name),
            0,
            0,
            "C",
        )

    def kid_card_number_th(self, id_card_number):
        x, y = self.set_position("minor")["card_number"]
        self.set_xy(x, y)
        self.cell(57, 6, "{}".format(id_card_number), 0, 0, "C")

    def kid_sign_th(self, title, first_name, middle_name, last_name):
        x, y = self.set_position("minor")["sign"]
        self.set_xy(x, y)
        self.cell(
            83,
            6,
            "{} {} {} {}".format(title, first_name, middle_name, last_name),
            0,
            0,
            "C",
        )

    def kid_address_th(self, address):
        x, y = self.set_position("minor")["address"]
        self.set_xy(x, y)
        self.cell(136, 6, "{}".format(address), 0, 0, "C")

    def kid_address2_th(self, city, county, state, zip_code, nation):
        self.set_xy(61, 73.4)
        self.cell(45, 6, "{}".format(city), 0, 0, "C")
        self.set_xy(134, 73.4)
        self.cell(50, 6, "{}".format(county), 0, 0, "C")
        self.set_xy(51, 83.1)
        self.cell(58, 6, "{}".format(state), 0, 0, "C")
        self.set_xy(128, 83)
        self.cell(54, 6, "{}".format(zip_code), 0, 0, "C")
        self.set_xy(51, 92.2)
        self.cell(58, 6, "{}".format(nation), 0, 0, "C")

    # new template english
    def kid_date_eng(self, date):
        x, y = self.set_position("minor")["date"]
        self.set_xy(x, y)
        self.cell(38, 6, "{}".format(date), 0, 0, "C")

    def kid_birthdate_eng(self, birthdate):
        x, y = self.set_position("minor")["birthdate"]
        self.set_xy(x, y)
        self.cell(54, 6, "{}".format(birthdate), 0, 0, "C")

    def kid_parent_name_eng(self, title, first_name, middle_name, last_name):
        x, y = self.set_position("minor")["parent_name"]
        self.set_xy(x, y)
        self.cell(
            138,
            6,
            "{} {} {} {}".format(title, first_name, middle_name, last_name),
            0,
            0,
            "C",
        )

    def kid_name_eng(self, title, first_name, middle_name, last_name):
        x, y = self.set_position("minor")["name"]
        self.set_xy(x, y)
        self.cell(
            158,
            6,
            "{} {} {} {}".format(title, first_name, middle_name, last_name),
            0,
            0,
            "C",
        )

    def kid_card_number_eng(self, id_card_number):
        x, y = self.set_position("minor")["card_number"]
        self.set_xy(x, y)
        self.cell(89, 6, "{}".format(id_card_number), 0, 0, "C")

    def kid_sign_eng(self, title, first_name, middle_name, last_name):
        x, y = self.set_position("minor")["sign"]
        self.set_xy(x, y)
        self.cell(
            71,
            6,
            "{} {} {} {}".format(title, first_name, middle_name, last_name),
            0,
            0,
            "C",
        )

    def kid_address_eng(self, address):
        x, y = self.set_position("minor")["address"]
        self.set_xy(x, y)
        self.cell(136, 6, "{}".format(address), 0, 0, "C")

    def kid_address2_eng(self, city, county, state, zip_code, nation):
        self.set_xy(32.5, 88.7)
        self.cell(72, 6, "{}".format(city), 0, 0, "C")
        self.set_xy(118, 88.7)
        self.cell(65, 6, "{}".format(county), 0, 0, "C")
        self.set_xy(34, 99.5)
        self.cell(69, 6, "{}".format(state), 0, 0, "C")
        self.set_xy(121, 99.5)
        self.cell(61.5, 6, "{}".format(zip_code), 0, 0, "C")
        self.set_xy(39, 109.5)
        self.cell(65, 6, "{}".format(nation), 0, 0, "C")
