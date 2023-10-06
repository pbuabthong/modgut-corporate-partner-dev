TITLE_DICT = {
    "Mr.": "นาย",
    "Mrs.": "นาง",
    "Ms.": "นางสาว",
    "Master": "เด็กชาย",
    "Miss": "เด็กหญิง"
}

RELIGION_DICT = {
    "buddhism": "พุทธ",
    "christianity": "คริสต์",
    "islam": "อิสลาม",
    "hinduism": "ฮินดู",
    "sikhism": "ซิกข์",
    "judaism": "ยูดาห์",
    "not-specified": "ไม่ระบุ",
}

def mapper_thai_title_name(title_name):
    return str(TITLE_DICT[title_name])

def mapper_thai_religion(religion):
    return str(RELIGION_DICT[religion])

def mapper_thai_gender(gender):
    return 'ชาย' if gender == 'male' else 'หญิง'