import os
from fpdf import fpdf
from pdfrw import PageMerge, PdfReader, PdfWriter
from datetime import datetime, date
import pytz

from django.conf import settings

from app_utils.helpers import strip_whitespace
from app_utils.mapper_translator import mapper_thai_title_name
from partner.models import partner

PROJECT_DIR = settings.BASE_DIR

# Set pdf font path
fpdf.FPDF_FONT_DIR = os.path.join(PROJECT_DIR, "static/fonts")


class PDFConsent(fpdf.FPDF):
    def __init__(self, account_type, version):
        super().__init__()
        self.orientation = "P"
        self.unit = "mm"
        self.format = "A4"
        self.account_type = account_type
        self.version = version
        self.positions = self.get_positions()

    def get_positions(self):
        # Positions mapping (w, h, x, y)
        return {
            "TH01": {
                "adult": {
                    "date": (36, 6, 32.5, 36.5),
                    "name": (56.5, 6, 49, 47),
                    "sign": (65, 6, 117.2, 90.5),
                    "id_card_number": (38.5, 6, 144.5, 47),
                },
                "minor": {
                    "date": (52, 6, 131, 45.5),
                    "name": (92, 6, 91.5, 107.7),
                    "sign": (84, 6, 101, 158.3),
                    "id_card_number": (54, 6, 128.5, 114.5),
                    "parent_name": (133, 6, 49, 55),
                    "address": (136, 6, 47, 64.5),
                    "city": (45, 6, 61, 73.4),
                    "county": (50, 6, 134, 73.4, 134, 73.4),
                    "state": (58, 6, 51, 83.1),
                    "zip_code": (54, 6, 128, 83),
                    "nation": (58, 6, 51, 92.2),
                },
            },
            "ENG01": {
                "adult": {
                    "date": (36, 6, 33, 46.5),
                    "name": (136, 6, 46, 56.5),
                    "sign": (64, 6, 119, 145.5),
                    "id_card_number": (96, 6, 85, 63.5),
                },
                "minor": {
                    "date": (36, 6, 147, 58),
                    "name": (155, 6, 26, 130),
                    "sign": (72, 6, 112, 63.5),
                    "id_card_number": (90, 6, 93, 140.5),
                    "parent_name": (133, 6, 45, 68.5),
                    "address": (136, 6, 48, 78.5),
                    "city": (72, 6, 32.5, 88.7),
                    "county": (65, 6, 118, 88.7),
                    "state": (69, 6, 34, 99.5),
                    "zip_code": (61.5, 6, 121, 99.5),
                    "nation": (65, 6, 39, 109.5),
                },
            },
            "TH02": {
                "adult": {
                    "date": (48, 6, 133, 35),
                    "name": (142, 6, 39, 45.5),
                    "id_card_number": (121, 6, 60, 55.5),
                    "sign": (78, 6, 105, 119.5),
                },
                "minor": {
                    "date": (56, 6, 128, 34),
                    "parent_name": (142, 6, 42, 43.5),
                    "id_card_number": (65, 6, 57, 52.7),
                    "name": (89, 6, 95, 59.5),
                    "birthdate": (40, 6, 38, 68.5),
                    "sign": (78, 6, 105, 115),
                },
            },
            "ENG02": {
                "adult": {
                    "date": (67, 6, 117, 46),
                    "name": (140, 6, 35, 56),
                    "id_card_number": (92, 6, 92, 65.5),
                    "sign": (64, 6, 120, 144.5),
                },
                "minor": {
                    "date": (65, 6, 119, 51.5),
                    "parent_name": (100, 6, 40, 61),
                    "id_card_number": (65, 6, 65, 67.5),
                    "name": (77, 6, 107, 74),
                    "birthdate": (58, 6, 38, 80.5),
                    "sign": (55, 6, 122, 116.5),
                },
            },
        }

    def set_position(self, element):
        return self.positions[self.version][self.account_type][element]

    def add_element(self, element, text, align="L"):
        w, h, x, y = self.set_position(element)
        self.set_xy(x, y)
        self.cell(w, h, text, 0, 0, align)

    def date(self, date):
        self.add_element("date", date, "C")

    def name(self, title, first_name, middle_name, last_name):
        full_name = f"{title} {first_name} {middle_name} {last_name}".strip()
        self.add_element("name", full_name)

    def sign(self, title, first_name, middle_name, last_name):
        full_name = f"{title} {first_name} {middle_name} {last_name}".strip()
        self.add_element("sign", full_name, "C")

    def id_card_number(self, id_card_number):
        self.add_element(
            "id_card_number",
            id_card_number,
            "C" if self.account_type == "minor" else "L",
        )

    def birthdate(self, birthdate):
        self.add_element(
            "birthdate", birthdate, "C" if self.account_type == "minor" else "L"
        )

    def parent_name(self, title, first_name, middle_name, last_name):
        full_name = f"{title} {first_name} {middle_name} {last_name}".strip()
        self.add_element("parent_name", full_name)

    def address(self, address):
        self.add_element("address", address)

    def address2(self, city, county, state, zip_code, nation):
        self.add_element("city", city)
        self.add_element("county", county)
        self.add_element("state", state)
        self.add_element("zip_code", zip_code)
        self.add_element("nation", nation)


class PDFRegPartner(PDFConsent):
    def __init__(self, account_type, version):
        super().__init__(account_type, version)

    def get_positions(self):
        # Positions mapping (w, h, x, y)
        return {
            "TH01": {
                "adult": {
                    "date": (30, 6, 150, 43),
                    "name": (138, 6, 42, 52.5),
                    "id_card_number": (120, 6, 60, 60),
                    "partner_name": (145, 6, 35, 91.4),
                    "sign": (60, 6, 122, 171.7),
                },
                "minor": {
                    "date": (30, 6, 150, 43),
                    "parent_name": (138, 6, 42, 52.5),
                    "name": (145, 6, 35, 73.8),
                    "birthdate": (77, 6, 42, 81),
                    "id_card_number": (120, 6, 60, 60),
                    "partner_name": (145, 6, 35, 112.5),
                    "sign": (60, 6, 122, 193),
                },
            },
            "ENG01": {
                "adult": {
                    "date": (60, 6, 122, 44.5),
                    "name": (105, 6, 30, 54.5),
                    "id_card_number": (125, 6, 55, 61.5),
                    "partner_name": (135, 6, 48, 99.2),
                    "sign": (70, 6, 108.5, 176.2),
                },
                "minor": {
                    "date": (60, 6, 122, 44.5),
                    "parent_name": (105, 6, 30, 57),
                    "name": (120, 6, 60, 71),
                    "id_card_number": (92, 6, 54, 64),
                    "birthdate": (77, 6, 40, 78),
                    "partner_name": (110, 6, 72, 115.5),
                    "sign": (72, 6, 107, 195.5),
                },
            },
        }

    def id_card_number(self, id_card_number):
        self.add_element(
            "id_card_number",
            id_card_number,
        )

    def birthdate(self, birthdate):
        self.add_element("birthdate", birthdate)

    def partner_name(self, partner_name):
        self.add_element("partner_name", partner_name)


def generate_real_path(folder_path, customer_id, version, consent_date, running_number):
    customer_part = f"{format(customer_id, '08d')}_cfv{version}_{consent_date.strftime('%d%m%Y')}_{running_number}.pdf"
    if folder_path.split("/")[1] == "reg_partner":
        customer_part = f"{format(customer_id, '08d')}_p{settings.PARTNER_ID}_cfv{version}_{consent_date.strftime('%d%m%Y')}_{running_number}.pdf"
    return f"{folder_path}/{customer_part}"


def create_pdf(
    folder_path,
    template_file,
    pdf,
    customer_id,
    version,
    consent_date,
    running_number,
):
    # Merge PDF with template and generated content
    reader = PdfReader(fdata=bytes(pdf.output()))
    infile = PdfReader(os.path.join(PROJECT_DIR, template_file))
    writer = PdfWriter()

    for i, page in enumerate(infile.pages):
        writer.addpage(page)
        PageMerge(writer.pagearray[i]).add(reader.pages[i]).render()

    real_path = generate_real_path(
        folder_path, customer_id, version, consent_date, running_number
    )

    writer.write(os.path.join(PROJECT_DIR, f"protected/client/{real_path}"))
    return real_path


def consent_adult_create_pdf(
    request,
    customer_id,
    custom_user_obj,
    running_number,
    consent_date=datetime.now(pytz.timezone('Asia/Bangkok')),
    version=None,
):
    version = version or ("ENG02" if custom_user_obj.pref_lang == "english" else "TH02")
    format_lang, format_version = version[:-2].lower(), int(version[-2:])
    template_file = f"static/consents/v{format_version}/adult_{format_lang}.pdf"
    title_name = (
        custom_user_obj.title
        if format_lang == "eng"
        else mapper_thai_title_name(custom_user_obj.title)
    )

    # create folder deployment/{}/consent/
    folder_path = f"u_{format(customer_id, '08d')}/consent"
    root_path = os.path.join(PROJECT_DIR, f"protected/client/{folder_path}")
    os.makedirs(root_path, exist_ok=True)

    # create pdf of text if we want to add
    pdf = PDFConsent(account_type="adult", version=version)
    pdf.set_margins(0, 0, 0)
    pdf.set_auto_page_break(False, margin=0.0)
    pdf.add_font("THSarabun", fname="THSarabun.ttf", uni=True)
    pdf.set_font("THSarabun", size=15)
    pdf.set_text_color(0, 0, 0)

    # first page
    pdf.add_page()
    pdf.date(consent_date.strftime("%d/%m/%Y"))
    pdf.name(
        title_name,
        strip_whitespace(custom_user_obj.first_name),
        strip_whitespace(custom_user_obj.middle_name),
        strip_whitespace(custom_user_obj.last_name),
    )
    pdf.id_card_number(strip_whitespace(custom_user_obj.identification_card_number))

    # second page
    pdf.add_page()
    pdf.sign(
        title_name,
        strip_whitespace(custom_user_obj.first_name),
        strip_whitespace(custom_user_obj.middle_name),
        strip_whitespace(custom_user_obj.last_name),
    )

    return create_pdf(
        folder_path,
        template_file,
        pdf,
        customer_id,
        version,
        consent_date,
        running_number,
    )


def consent_minor_create_pdf(
    request,
    customer_id,
    custom_user_obj,
    address_obj,
    parent_custom_user_obj,
    running_number,
    consent_date=datetime.now(pytz.timezone('Asia/Bangkok')),
    version=None,
):
    version = version or ("ENG02" if custom_user_obj.pref_lang == "english" else "TH02")
    format_lang, format_version = version[:-2].lower(), int(version[-2:])
    template_file = f"static/consents/v{format_version}/minor_{format_lang}.pdf"
    parent_title_name = (
        parent_custom_user_obj.title
        if format_lang == "eng"
        else mapper_thai_title_name(parent_custom_user_obj.title)
    )
    title_name = (
        custom_user_obj.title
        if format_lang == "eng"
        else mapper_thai_title_name(custom_user_obj.title)
    )

    # create folder deployment/{}/consent/
    folder_path = f"u_{format(customer_id, '08d')}/consent"
    root_path = os.path.join(PROJECT_DIR, f"protected/client/{folder_path}")
    os.makedirs(root_path, exist_ok=True)

    # create pdf of text if we want to add
    pdf = PDFConsent(account_type="minor", version=version)
    pdf.set_margins(0, 0, 0)
    pdf.set_auto_page_break(False, margin=0.0)
    pdf.add_font("THSarabun", fname="THSarabun.ttf", uni=True)
    pdf.set_font("THSarabun", size=15)
    pdf.set_text_color(0, 0, 0)

    # first page
    pdf.add_page()
    pdf.date(consent_date.strftime("%d/%m/%Y"))
    pdf.parent_name(
        parent_title_name,
        strip_whitespace(parent_custom_user_obj.first_name),
        strip_whitespace(parent_custom_user_obj.middle_name),
        strip_whitespace(parent_custom_user_obj.last_name),
    )

    if format_version == 1:
        pdf.id_card_number(
            strip_whitespace(custom_user_obj.identification_card_number)
        )
    else:
        pdf.id_card_number(strip_whitespace(parent_custom_user_obj.identification_card_number))

    pdf.name(
        title_name,
        strip_whitespace(custom_user_obj.first_name),
        strip_whitespace(custom_user_obj.middle_name),
        strip_whitespace(custom_user_obj.last_name),
    )
    if format_version == 2:
        pdf.birthdate(custom_user_obj.dob.strftime("%d/%m/%Y"))

    # second page
    pdf.add_page()

    # third page
    if version == "ENG01":
        pdf.add_page()

    pdf.sign(
        parent_title_name,
        strip_whitespace(parent_custom_user_obj.first_name),
        strip_whitespace(parent_custom_user_obj.middle_name),
        strip_whitespace(parent_custom_user_obj.last_name),
    )

    return create_pdf(
        folder_path,
        template_file,
        pdf,
        customer_id,
        version,
        consent_date,
        running_number,
    )


def reg_partner_adult_create_pdf(
    request,
    customer_id,
    custom_user_obj,
    running_number,
    consent_date=datetime.now(pytz.timezone('Asia/Bangkok')),
    version=None,
):
    version = version or ("ENG01" if custom_user_obj.pref_lang == "english" else "TH01")
    format_lang, format_version = version[:-2].lower(), int(version[-2:])
    template_file = f"static/reg_partner/v{format_version}/adult_{format_lang}.pdf"
    title_name = (
        custom_user_obj.title
        if format_lang == "eng"
        else mapper_thai_title_name(custom_user_obj.title)
    )
    partner_obj = partner.objects.get(id=settings.PARTNER_ID)
    partner_name = (
        partner_obj.name_en
        if format_lang == "eng" or partner_obj.name_th is None
        else partner_obj.name_th
    )

    # create folder deployment/{}/consent/
    folder_path = f"u_{format(customer_id, '08d')}/reg_partner"
    root_path = os.path.join(PROJECT_DIR, f"protected/client/{folder_path}")
    os.makedirs(root_path, exist_ok=True)

    # create pdf of text if we want to add
    pdf = PDFRegPartner(account_type="adult", version=version)
    pdf.set_margins(0, 0, 0)
    pdf.set_auto_page_break(False, margin=0.0)
    pdf.add_font("THSarabun", fname="THSarabun.ttf", uni=True)
    pdf.set_font("THSarabun", size=15)
    pdf.set_text_color(0, 0, 0)

    # first page
    pdf.add_page()
    pdf.date(consent_date.strftime("%d/%m/%Y"))
    pdf.name(
        title_name,
        strip_whitespace(custom_user_obj.first_name),
        strip_whitespace(custom_user_obj.middle_name),
        strip_whitespace(custom_user_obj.last_name),
    )
    pdf.id_card_number(strip_whitespace(custom_user_obj.identification_card_number))
    pdf.partner_name(strip_whitespace(partner_name))
    pdf.sign(
        title_name,
        strip_whitespace(custom_user_obj.first_name),
        strip_whitespace(custom_user_obj.middle_name),
        strip_whitespace(custom_user_obj.last_name),
    )

    return create_pdf(
        folder_path,
        template_file,
        pdf,
        customer_id,
        version,
        consent_date,
        running_number,
    )


def reg_partner_minor_create_pdf(
    request,
    customer_id,
    custom_user_obj,
    parent_custom_user_obj,
    running_number,
    consent_date=datetime.now(pytz.timezone('Asia/Bangkok')),
    version=None,
):
    version = version or ("ENG01" if custom_user_obj.pref_lang == "english" else "TH01")
    format_lang, format_version = version[:-2].lower(), int(version[-2:])
    template_file = f"static/reg_partner/v{format_version}/minor_{format_lang}.pdf"
    title_name = (
        custom_user_obj.title
        if format_lang == "eng"
        else mapper_thai_title_name(custom_user_obj.title)
    )
    parent_title_name = (
        parent_custom_user_obj.title
        if format_lang == "eng"
        else mapper_thai_title_name(parent_custom_user_obj.title)
    )
    partner_obj = partner.objects.get(id=settings.PARTNER_ID)
    partner_name = (
        partner_obj.name_en
        if format_lang == "eng" or partner_obj.name_th is None
        else partner_obj.name_th
    )

    # create folder deployment/{}/consent/
    folder_path = f"u_{format(customer_id, '08d')}/reg_partner"
    root_path = os.path.join(PROJECT_DIR, f"protected/client/{folder_path}")
    os.makedirs(root_path, exist_ok=True)

    # create pdf of text if we want to add
    pdf = PDFRegPartner(account_type="minor", version=version)
    pdf.set_margins(0, 0, 0)
    pdf.set_auto_page_break(False, margin=0.0)
    pdf.add_font("THSarabun", fname="THSarabun.ttf", uni=True)
    pdf.set_font("THSarabun", size=15)
    pdf.set_text_color(0, 0, 0)

    # first page
    pdf.add_page()
    pdf.date(consent_date.strftime("%d/%m/%Y"))
    pdf.parent_name(
        parent_title_name,
        strip_whitespace(parent_custom_user_obj.first_name),
        strip_whitespace(parent_custom_user_obj.middle_name),
        strip_whitespace(parent_custom_user_obj.last_name),
    )
    pdf.id_card_number(
        strip_whitespace(parent_custom_user_obj.identification_card_number)
    )
    pdf.name(
        title_name,
        strip_whitespace(custom_user_obj.first_name),
        strip_whitespace(custom_user_obj.middle_name),
        strip_whitespace(custom_user_obj.last_name),
    )
    pdf.birthdate(custom_user_obj.dob.strftime("%d/%m/%Y"))
    pdf.partner_name(strip_whitespace(partner_name))
    pdf.sign(
        parent_title_name,
        strip_whitespace(parent_custom_user_obj.first_name),
        strip_whitespace(parent_custom_user_obj.middle_name),
        strip_whitespace(parent_custom_user_obj.last_name),
    )

    return create_pdf(
        folder_path,
        template_file,
        pdf,
        customer_id,
        version,
        consent_date,
        running_number,
    )


def check_is_store_in_system(real_path):
    return os.path.exists(
        os.path.join(
            settings.BASE_DIR,
            "protected/client/",
            real_path,
        )
    )
