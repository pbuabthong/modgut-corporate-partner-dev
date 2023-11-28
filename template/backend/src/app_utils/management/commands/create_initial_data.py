from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group
from partner.models import partner
from account.models import display_role
from django.contrib.auth import get_user_model
from affiliate.models import affiliate
User = get_user_model()

class Command(BaseCommand):
    help = 'Create initial data for your app'

    def handle(self, *args, **options):
        self.create_initial_data()

        self.stdout.write(self.style.SUCCESS('Successfully created initial data'))

    def create_initial_data(self):
        parnter_name_list = ['โรงพยาบาลพญาไท', 'โรงพยาบาลกรุงเทพ']
        parnter_email_list = ['payathai-demo@gmail.com', 'bangkok-demo@gmail.com']
        parnter_id_list = ['payathai-demo', 'bangkok-demo']
        # Check if there are no partners
        # if partner.objects.count() == 0:
        #     # Create partner config as wanted
        #     partner_obj = partner.objects.create(
        #         name='N-Health',
        #         logo_image='',
        #         type='Group of Hospital',
        #         domain_slug='n-health',
        #         theme_config_key = 0,
        #         max_super_admin = 5,
        #         max_admin = 5,
        #         allow_direct_contact = False,
        #         pref_lang = 'thai',
        #         notify_lang = 'thai',
        #         is_lifestyle_questionnaire_required = False,
        #         is_report_send_to_customer = False,
        #         required_modgut_doctor_approver = False,
        #         required_head_approver = False,
        #         location = 'กรุงเทพ',
        #     )
        #     # add affiliate (create 2 aff for partner, manual demo another one)
        #     affiliate.objects.bulk_create([
        #         affiliate(
        #             id = parnter_id_list[i],
        #             partner = partner_obj,
        #                 name = parnter_name_list[i],
        #                 location = 'กรุงเทพ',
        #                 primary_email = parnter_email_list[i],
        #                 type = 'Hospital',
        #                 max_site_admin = 5,
        #                 max_doctor = 5,
        #                 max_nurse=5,
        #                 is_active = True
        #         ) for i in range(2)
        #     ])
        #     # Check if there are existing groups
        #     if Group.objects.exists():
        #         # Create display role config for each group
        #         for each_role in Group.objects.all():
        #             display_role.objects.create(
        #                 name=each_role.name,
        #                 role=each_role,
        #                 partner=partner_obj,
        #                 deletable = False
        #             )
            
            # #  Create super admin user
            # super_admin_role_obj = Group.objects.get(name='Super Admin')
            # User.objects.create_user(
            #     id='luffy',
            #     first_name='Monkey',
            #     middle_name='D.',
            #     last_name='Luffy',
            #     email='luffy@gmail.com',
            #     account_mobile='0912345678',
            #     role=super_admin_role_obj,
            #     display_role=display_role.objects.get(role=super_admin_role_obj),
            #     partner=partner_obj,
            #     belong_admin_unit=True,
            #     username='luffy',
            #     password='12345678'
            # )
            # luffy = User.objects.get(username='luffy')
            # luffy.groups.add(super_admin_role_obj)

            # #  Create site admin user
            # site_admin_role_obj = Group.objects.get(name='Site Admin')
            # User.objects.create_user(
            #     id='chopper',
            #     first_name='Tony',
            #     middle_name='Tony',
            #     last_name='Chopper',
            #     email='chopper@gmail.com',
            #     account_mobile='0147852369',
            #     affiliate=affiliate.objects.get(id='payathai-demo'),
            #     role=site_admin_role_obj,
            #     display_role=display_role.objects.get(role=site_admin_role_obj),
            #     partner=partner_obj,
            #     belong_admin_unit=True,
            #     username='chopper',
            #     password='12345678'
            # )
            # chopper = User.objects.get(username='chopper')
            # chopper.groups.add(site_admin_role_obj)

            # # create doctor
            # doctor_role = Group.objects.get(name='Doctor')
            # User.objects.create_user(
            #     id='Portgas',
            #     first_name='Portgas',
            #     middle_name='D.',
            #     last_name='Rouge',
            #     email='Rouge@gmail.com',
            #     account_mobile='0347852369',
            #     affiliate=affiliate.objects.get(id='payathai-demo'),
            #     role=doctor_role,
            #     display_role=display_role.objects.get(role=doctor_role),
            #     partner=partner.objects.get(id=1),
            #     belong_admin_unit=False,
            #     username='Rouge',
            #     password='12345678'
            # )
            # rouge = User.objects.get(username='Rouge')
            # rouge.groups.add(doctor_role)

            # User.objects.create_user(
            #     id='Roger',
            #     first_name='Gol',
            #     middle_name='D.',
            #     last_name='Roger',
            #     email='Roger@gmail.com',
            #     account_mobile='0447852369',
            #     affiliate=affiliate.objects.get(id='bangkok-demo'),
            #     role=doctor_role,
            #     display_role=display_role.objects.get(role=doctor_role),
            #     partner=partner.objects.get(id=1),
            #     belong_admin_unit=False,
            #     username='Roger',
            #     password='12345678'
            # )
            # roger = User.objects.get(username='Roger')
            # roger.groups.add(doctor_role)


# demo add affiliate_customer