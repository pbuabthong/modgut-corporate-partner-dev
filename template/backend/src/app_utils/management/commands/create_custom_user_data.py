import sys,random, time, pytz
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
from collections import OrderedDict
from faker import Faker
from django.core.management.base import BaseCommand
# from django.contrib.auth import get_user_model
from django.utils import timezone

from user_profile.models import custom_user, role, address
from questionnaire.models import questionnaire_v2
from qr_code.models import batch, qr_table
from mykits.models import lab_test
from test_order.models import test_order
from affiliate.models import affiliate_customer, affiliate
from partner.models import partner
from user_account.models import customer

# from ._cypress_test_data import generate_test_data, remove_test_data
from app_utils.management.commands.constrains import *


class Command(BaseCommand):
    help = 'seed database for testing and development.'

    def add_arguments(self, parser):
        parser.add_argument('--number', type=int, help='Number of data')
        parser.add_argument('--seed', type=int, help='Seed to use for generating data')
        parser.add_argument('--gen-test-data', action='store_true', help='Generate cypress test data')
        parser.add_argument('--remove-test-data', action='store_true', help='Remove cypress test data')

    def handle(self, *args, **options):
        self.exit_code = 0
        self.stdout.write('seeding data...')
        try:
            # if options.get('gen_test_data'):
            #     self.stdout.write('Generating test data...')
            #     generate_test_data()
            # elif options.get('remove_test_data'):
            #     self.stdout.write('Removing test data...')
            #     remove_test_data()
            # else:
            start_timer = time.perf_counter()
            run_seed(options)
            self.stdout.write('done.')
            # stop timer
            stop_timer = time.perf_counter()
            print(f"> Time to processing: {stop_timer-start_timer:0.4f} seconds")
        except Exception as e:
            self.stdout.write(self.style.ERROR(str(e)))
            self.exit_code = 1
        finally:
            sys.exit(self.exit_code)

def generate_random_datetime_bkk(year=2023):
    # Set the time zone to Bangkok
    bkk_timezone = pytz.timezone('Asia/Bangkok')

    # Define the start and end datetime for the year 2023
    start_datetime = datetime(year, 1, 1, tzinfo=bkk_timezone)
    end_datetime = datetime(year + 1, 1, 1, tzinfo=bkk_timezone) - timedelta(seconds=1)

    # Generate a random datetime within the specified range
    random_datetime = start_datetime + timedelta(seconds=random.randint(0, int((end_datetime - start_datetime).total_seconds())))

    return random_datetime

# Example usage

def write_to_log(username, password):
    # Open the file in write mode
    with open('user_log.txt', 'a') as file:
        # Write the username and password to the file
        file.write(f'Username: {username}, Password: {password}\n')

def create_health_data():

    have_underlying_disease     = random.choice([True, False])
    have_abnormality            = random.choice([True, False])


    underlying_diseases = {
        "โรคตับแข็ง": False,
        "โรคเบาหวาน": False,
        "โรคซึมเศร้า": False,
        "โรควิตกกังวล": False,
        "โรคไบโพล่าร์": False,
        "ภาวะไขมันพอกตับ": False,
        "โรคหลอดเลือดสมอง": False,
        "ภาวะหลอดเลือดแข็ง": False,
        "โรคลำไส้แปรปรวน (IBS)": False,
        "ภาวะความดันโลหิตสูง": False,
        "ภาวะไขมันในเลือดสูง": False,
        "โรคมะเร็งลำไส้ใหญ่ (CRC)": False,
        "โรคแผลในกระเพาะอาหาร": False,
        "โรคกระเพาะอาหารแปรปรวน (FD)": False,
        "ภาวะหลอดเลือดมีลิ่มเลือด": False,
        "โรคลำไส้อักเสบเรื้อรัง (IBD)": False
    }
    abnormalities = {
        "นอนกรน": False,
        "ปวดหัว": False,
        "ไมเกรน": False,
        "ท้องผูก": False,
        "ผื่นแพ้": False,
        "ภูมิแพ้": False,
        "ซึมเศร้า": False,
        "ท้องเสีย": False,
        "กรดไหลย้อน": False,
        "นอนหลับไม่สนิท": False,
        "ท้องอืดท้องเฟ้อ": False,
        "ปวดเมื่อยกล้ามเนื้อ": False,
        "เหนื่อยและไม่มีแรงบ่อย ๆ": False
    }

    if have_underlying_disease: other_underlying_disease = random.choice(["โรค1", "โรค2", "โรค3"])
    else: other_underlying_disease = None

    if have_abnormality: other_abnormalities = random.choice(["โรค1", "โรค2", "โรค3"])
    else: other_abnormalities = None

    return have_underlying_disease, other_underlying_disease, underlying_diseases, have_abnormality, other_abnormalities, abnormalities



def run_seed(options):
    th_faker = Faker('th_TH')
    en_faker = Faker('en_US')

    seed = options.get('seed')
    count = options.get('number') or 1

    if count > 9999:
        raise Exception('Maximum number of data is 9999')

    if seed is not None:
        print(f'using seed: {seed}')
        th_faker.seed_instance(seed)
        en_faker.seed_instance(seed)


    # Prepare default role
    role_obj, is_created_role = role.objects.get_or_create(pk=1)
    if is_created_role:
        role_obj.role_name = 'customer'
        role_obj.save()

    auto_batch, _ = batch.objects.get_or_create(
        batch_id='AGGENPXXXX-0001-9999',
        exp_date=timezone.now() + relativedelta(years=1)
    )

    for i in range(count): # count=300, 300-600, 600-1000, 600-1001
        test_package = en_faker.random_element(['P1', 'P2', 'P3', 'P4'])
        qr_table_obj = qr_table.objects.create(
            id=en_faker.bothify(f'AGGEN{test_package}#########'),
            batch_id=auto_batch,
            hash_code=en_faker.bothify('auto-gen#-?#?#-#?#?'),
            key=0, status='REG',
            test_package=test_package,
            url=''
        )

        # Prepare data
        sub_district = None
        district = None
        province = None
        county = None
        city = None
        state = None

        nationality = en_faker.random_elements(OrderedDict([('Thai', 0.9), ('Other', 0.1)]), length=1, use_weighting=True)[0]
        if nationality == 'Thai':
            faker = th_faker
            pref_lang = en_faker.random_elements(OrderedDict([('thai', 0.7), ('english', 0.3)]), length=1, use_weighting=True)[0]
            inter_call_code = 'Thailand +66'
            sub_district = faker.tambon()
            district = faker.amphoe()
            province = faker.province()
        else:
            faker = en_faker
            pref_lang = 'english'
            inter_call_code = en_faker.random_element(international_call_code_list)
            county = faker.city()
            city = faker.administrative_unit()
            state = faker.state()

        religion = en_faker.random_element(religion_list)
        country = faker.current_country()
        user_address = faker.street_address()
        zip_code = faker.postcode()

        exp_date = en_faker.date_this_century(False, True)
        created_at = datetime.now()
        updated_at = datetime.now()
        register_date = datetime.now()
        weight = faker.pyint(1, 9999)
        height = faker.pyint(1, 9999)
        bmi = weight/((height/100)**2)

        first_name = faker.first_name()
        last_name = faker.last_name()
        middle_name = faker.random_elements(OrderedDict([(faker.first_name(), 0.1), ('', 0.9)]), length=1, use_weighting=True)[0]
        email = f"{i+1}_" + faker.safe_email()
        mobile = faker.msisdn()
        username = en_faker.user_name() + f"_{i+1}"
        password = en_faker.slug()
        date_of_brith = en_faker.date_of_birth(minimum_age=18, maximum_age=100)
        gender = en_faker.random_element(['male', 'female'])
        age = relativedelta(datetime.now().date(), date_of_brith).years
        title = 'Mr.' if gender == 'male' else en_faker.random_element(['Ms.', 'Mrs.'])
        id_card_number = faker.ssn().replace('-', '')

        # create health data
        have_underlying_disease, other_underlying_disease, underlying_diseases, have_abnormality, other_abnormalities, abnormalities = create_health_data()

        # Create user and print username, password
        user_obj = customer.objects.create(
            username = username, email = email, password = password, is_tac_accepted=True, is_email_verified=True,
            first_name=first_name, middle_name=middle_name, last_name=last_name, system_created_acc='seeder',
            date_joined = generate_random_datetime_bkk()
        )
        print(f"{i+1}\t{user_obj.username}\t{password}")
        # Call the function to write to the log
        # write_to_log(user_obj.username, password)

        custom_user_obj = custom_user.objects.create(
            user_id=user_obj, role_id=role_obj, title=title, first_name=first_name, middle_name=middle_name,
            last_name=last_name, dob=date_of_brith, mobile=mobile, identification_card_number=id_card_number,
            age_at_reg=age, gender=gender, nationality=nationality, pref_lang=pref_lang,
            inter_call_code=inter_call_code, religion=religion,

            # Health Data
            have_underlying_disease     = have_underlying_disease,
            have_abnormality            = have_abnormality,
            underlying_diseases         = underlying_diseases,
            other_underlying_diseases   = other_underlying_disease,
            abnormalities               = abnormalities,
            other_abnormalities         = other_abnormalities,

            created_at = generate_random_datetime_bkk(),
            updated_at = generate_random_datetime_bkk(),
        )

        address.objects.create(
            address=user_address, custom_user_id=custom_user_obj, country=country, sub_district=sub_district,
            district=district, province=province, zip_code=zip_code, city=city, county=county,
            loc_state=state,
        )

        running_id = questionnaire_v2.objects.latest('id').id + 1 if questionnaire_v2.objects.exists() else 1
        qtn_obj = questionnaire_v2.objects.create(pk=running_id,start_qtn=timezone.now())
        # questionnaire_v2_fields = filter(lambda field: field.name.startswith('q') or field.name.startswith('finish'), questionnaire_v2._meta.get_fields())
        # for field in questionnaire_v2_fields:
        #     if field.name.startswith('q'):
        #         value = th_faker.text(max_nb_chars=20)
        #     else:
        #         value = timezone.now()
        #     setattr(qtn_obj, field.name, value)

        # qtn_obj.save()

        # random affilate & doc
        rand_val = random.choice([0, 1])
        affiliates_id = ['payathai-demo', 'bangkok-demo']
        docts = ['Portgas', 'Roger']

        lab_test_obj = lab_test.objects.create(
            tube_id=qr_table_obj.id, 
            hash_code=qr_table_obj.hash_code,
            status=en_faker.random_element(['PREP']),
            created_at=created_at, 
            updated_at=updated_at, 
            first_name=first_name, middle_name=middle_name, last_name=last_name,
            dob=date_of_brith, 
            age=age, 
            gender=gender, 
            religion=religion, 
            bmi=bmi, weight=weight, 
            height=height, 
            mobile=mobile, 
            inter_call_code=inter_call_code, 
            address=user_address,
            sub_district=sub_district, 
            district=district, 
            province=province, 
            zip_code=zip_code, 
            city=city, 
            county=county, 
            loc_state=state,
            custom_user_id=custom_user_obj.id, 
            questionnaire_v1_id=None, 
            questionnaire_v2_id=qtn_obj.id, 
            finished_questionnaire=True, 
            exp_date=exp_date, title=title, 
            identification_card_number=id_card_number,
            test_package=test_package, 
            is_collect_date_noti_showed=False, 
            consent_id='', 
            nationality=nationality, 
            pref_lang=pref_lang,
            register_date=register_date, 
            is_five_date_dietary_filled=False, 
            recent_residential_country=country,

            # Health Data
            have_underlying_disease     = have_underlying_disease,
            have_abnormality            = have_abnormality,
            underlying_diseases         = underlying_diseases,
            other_underlying_diseases   = other_underlying_disease,
            abnormalities               = abnormalities,
            other_abnormalities         = other_abnormalities,

            # Corporate Data
            lab_number = str(lab_number[i]),
            partner_id = 1,
            affiliate_id = affiliates_id[rand_val],
            doctor_partner_id = docts[rand_val]
        )

        test_order_obj = test_order.objects.create(
            order_id=faker.bothify('AG####-####'),
            test_kit_code=qr_table_obj.hash_code,
            gsc_cust_id=custom_user_obj.id,
            lab_test_id=lab_test_obj.id,
            receive2lab_by='Auto-generated',
            test_package=test_package,
            mg_status=faker.random_element(list(map(lambda k: k[0], test_order.MODGUT_STATUS_CHOICES))),
            gsc_status=faker.random_element(list(map(lambda k: k[0], test_order.GSC_STATUS_CHOICES))),
        )

        # TODO: generate another data

        # affiliate_customer
        affiliate_name = random.choice(['bangkok-demo', 'payathai-demo'])
        affiliate_customer_obj = affiliate_customer.objects.create(
            customer_id = user_obj.id,
            affiliate = affiliate.objects.get(id=affiliate_name),
            hn = "HN-%07d" %user_obj.id
        )
