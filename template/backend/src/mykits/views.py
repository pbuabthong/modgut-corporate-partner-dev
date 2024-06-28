from django.conf import settings
from django.http import JsonResponse, Http404
from django.shortcuts import get_object_or_404
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from authentication.decorators import permission_required

from app_utils.changes import check_changes
from app_utils.query_request import (
    filter_by_parts_single,
    get_limit,
)
from app_utils.error import CustomErrorAsDict, get_custom_error_dict
from app_utils.send_email_partner import send_email_corp

from mykits.utils import get_accepted_biz_dis
from user_account.utils import check_active_client, check_complete_profile, update_customer_data
from account.utils import is_exactly_doctor

from affiliate.models import affiliate, affiliate_customer
from test_order.models import test_order
from qr_code.models import qr_table, MINOR_PACKAGES, ALLOW_PACKAGES
from mykits.models import lab_test
from user_profile.models import custom_user
from questionnaire.models import questionnaire_v2
from affiliate.models import affiliate, affiliate_customer
from consents.models import consent
from partner.models import partner
from mykits.serializers import (
    TestKitRegisteredListSerializer,
    TestKitRelatedInfoSerializer,
)
from customer.models import register_with_partner

from rest_framework.views import APIView, status
from rest_framework.permissions import IsAuthenticated

from datetime import date
import logging
import datetime
logging = logging.getLogger(__name__)


class KitPackage(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Getting test kit's package information from D4:qr_table
        @params hash_code   REQUIRED    Hash code of the test kit
        """
        try:
            # Get package information from D4:qr_table
            hash_code = request.GET.get("hash_code", None)
            qr_table_obj = get_object_or_404(qr_table, hash_code=hash_code)

            # [VALIDATION] Check for expired hash_code
            # TODO: Check 30 days before expire date
            expire_date = qr_table_obj.batch_id.exp_date
            if date.today() > expire_date:
                raise CustomErrorAsDict(
                    {
                        "error": "This test kit has expired",
                        "error_i18n": "testKitExpired",
                    }
                )

            # [VALIDATION] Check for minor packages
            package_id = qr_table_obj.test_package
            if package_id not in ALLOW_PACKAGES:
                raise CustomErrorAsDict(
                    {
                        "error": "This package are not available for this system.",
                        "error_i18n": "packagesNotAvailable",
                    }
                )

            # [VALIDATION] Check business and distributor
            biz_dis_pkg = qr_table_obj.id[:5]
            target_biz = biz_dis_pkg[:2]
            target_dis = biz_dis_pkg[2:5]

            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            accepted = get_accepted_biz_dis(partner_obj, target_biz)

            # If bussiness is rp (replacement)
            if target_biz == 'RP':
                # Get custom_user_id of who registing
                user_id = request.GET.get("user_id", None)
                custom_user_id = get_object_or_404(custom_user, user_id=user_id).id

                # Get custom_user_id of customer that registered the old test kit
                replacement_of_id = qr_table_obj.as_replacement_of_id
                replacement_of_obj = get_object_or_404(qr_table, id=replacement_of_id)
                registered_custom_id =  replacement_of_obj.registered_custom_user_id

                # Check id of user who registered the kit that was replaced
                if ( custom_user_id != registered_custom_id ):
                    raise CustomErrorAsDict(
                        {
                            "error": f"This replacement sample collection kit cannot register in this account. It should register by customer_user_id = {registered_custom_id}",
                            "error_i18n": "replacementNotAllowedThisAccount",
                            "info": target_biz,
                        }
                )

                # Check old test kit is registered from this partner
                partner_id = str(request.user.partner_id)
                replacement_partner_id = str(get_object_or_404(lab_test, tube_id=replacement_of_id).partner_id)
                if (partner_id != replacement_partner_id):
                    raise CustomErrorAsDict(
                        {
                            "error": f"This replacement sample collection kit cannot register in this partner. It should register in partner_id = {replacement_partner_id}",
                            "error_i18n": "replacementNotAllowedThisPartner",
                            "info": target_biz,
                        }
                )

            if target_biz not in accepted["businesses"] and target_biz != 'RP':
                raise CustomErrorAsDict(
                    {
                        "error": f"Business({target_biz}) is not allowed",
                        "error_i18n": "businessNotAllowed",
                        "info": target_biz,
                    }
                )

            if target_dis not in accepted["distributors"] and target_biz != 'RP':
                raise CustomErrorAsDict(
                    {
                        "error": f"Distributor({target_dis}) is not allowed",
                        "error_i18n": "distributorNotAllowed",
                        "info": target_dis,
                    }
                )

            # Get package name and account type (my/family)
            package_name = qr_table_obj.get_test_package_display()

            package_account_type = (
                "family" if qr_table_obj.test_package in MINOR_PACKAGES else "my"
            )

            result = {
                "package_name": package_name,
                "package_account_type": package_account_type,
                "package_id": package_id,
            }

            logging.info(
                f"user({request.user}) was getting tube with package({package_id})."
            )
            return JsonResponse(result)

        # Except when hash_code is not found
        except Http404:
            logging.info(
                f"user({request.user}) searched for invalid tube with hash_code({hash_code})."
            )
            return JsonResponse(
                {
                    "error": "Not found",
                    "error_i18n": "notFoundTubeId",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except CustomErrorAsDict as e:
            logging.info(
                f"user({request.user}) failed to get tube package type: {e.error}."
            )
            return JsonResponse(
                get_custom_error_dict(e),
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Except when other error occurs
        except Exception as exception:
            logging.error(
                f"user({request.user}) failed to get tube dietary package type: Error occured, {str(exception)}."
            )
            return JsonResponse(
                {
                    "error": "Error occured while getting tube dietary package type",
                    "error_i18n": "getTubePackageType",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class KitRegistration(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get registered test kit from D3:lab_test to check if:
        - There is a kit that already registered and in status UNDERGOING_STATUS
        - There is a kit with same lab number, same affiliate id
        """
        UNDERGOING_STATUS = [
            "PREP",
            "SAMP",
            "DLVR",
            "Received to Lab",
            "In Process of Analysis",
        ]
        try:
            user_id = request.GET.get("user_id", None)
            custom_user_obj = get_object_or_404(custom_user, user_id=user_id)
            
            # Get registered test kit from D3:lab_test
            some_lab_test_in_undergoing_status = lab_test.objects.filter(
                custom_user=custom_user_obj.id, status__in=UNDERGOING_STATUS
            ).exists()

            # Check if there is a kit with same lab number, same affiliate id
            lab_number = request.GET.get("lab_number", None)
            existing_lab_number = lab_test.objects.filter(
                lab_number=lab_number, affiliate_id=request.user.affiliate_id
            ).exists()

            # If clientship_status is not active
            is_active_clientship = check_active_client(user_id)

            return JsonResponse(
                {
                    "has_undergoing": some_lab_test_in_undergoing_status,
                    "existing_lab_number": existing_lab_number,
                    "is_active_clientship": is_active_clientship,
                },
                status=status.HTTP_200_OK,
            )

        except Http404:
            logging.error(
                f"user({request.user}) failed to get registered test kit: Cannot find customer({user_id})."
            )
            return JsonResponse(
                {
                    "error": "Cannot find customer with provided id",
                    "error_i18n": "customerNotFound",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as e:
            logging.error(
                f"user({request.user}) failed to get registered test kit: Error occured, {str(e)}."
            )
            return JsonResponse(
                {
                    "error": "Error occured while getting registered test kit",
                    "error_i18n": "getRegisteredTestKit",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    @method_decorator(permission_required("create_test_kit"))
    def post(self, request):
        """
        Register new test kit into D3:lab_test
        """

        try:
            data = request.data
            partner_obj = request.user.partner
            affiliate_id = request.user.affiliate_id

            # Validate current user has affiliate
            if not affiliate_id:
                raise CustomErrorAsDict(
                    {
                        "error": "Current user has no affiliate",
                        "error_i18n": "currentUserHasNoAffiliate",
                    }
                )

            # Getting related objects
            custom_user_obj = get_object_or_404(custom_user, user_id=data["id"])
            qrcode_obj = get_object_or_404(qr_table, hash_code=data["hash_code"])
            batch_obj = qrcode_obj.batch_id

            # If clientship_status is not active
            is_active_clientship = check_active_client(data["id"])
            if not is_active_clientship:
                logging.info(
                    f'user({request.user}) was trying to register new test kit with hash_code({qrcode_obj.hash_code}) for customer({data["id"]}) but clientship_status of this customer is inactive.'
                )
                return JsonResponse(
                    {
                        "error": "Customer's clientship_status is inactive.",
                        "error_i18n": "clientshipStatusIsInactive"
                     },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # If changes are found, update customer data and unconsent, otherwise go to next step
            changed = check_changes(
                custom_user_obj.__dict__, data, deep=True, except_id=True
            )
            if changed:
                is_incomplete_profile = not check_complete_profile(custom_user_obj)
                update_customer_data(
                    id=data["id"],
                    data=data,
                    on_kit_registration=True,
                    is_incomplete_profile=is_incomplete_profile
                )

            # Get current active consent
            current_active_consents = consent.objects.filter(
                user=data["id"], status="active"
            )

            if not current_active_consents.exists():
                logging.info(
                    f'user({request.user}) was trying to register new test kit with hash_code({qrcode_obj.hash_code}) for customer({data["id"]}) but no active consent due to changes in customer data or no consent found.'
                )
                return JsonResponse(
                    {"error": "No active consent found", "key": "noActiveConsent"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Check if hash_code is already registered
            if lab_test.objects.filter(hash_code=qrcode_obj.hash_code).exists():
                logging.info(
                    f'user({request.user}) was trying to register new test kit with hash_code({qrcode_obj.hash_code}) for customer({data["id"]}) but hash_code is already registered.'
                )
                return JsonResponse(
                    {
                        "error": "Hash code is already registered",
                        "error_i18n": "hashCodeAlreadyRegistered",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )
            
            # Check is allow package
            package_id = qrcode_obj.test_package
            if package_id not in ALLOW_PACKAGES:
                return JsonResponse(
                    {
                        "error": "This package are not available for this system.",
                        "error_i18n": "packagesNotAvailable",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Check types of registrable accounts
            is_minor = bool(data["parent_profile"]["id"] if data["parent_profile"] else False)
            is_minor_package = bool(package_id in MINOR_PACKAGES)
            if ( (is_minor_package and not is_minor) or ( not is_minor_package and is_minor)):
                return JsonResponse(
                    {
                        "error": "Type of registrable account does not match this type of customer account.",
                        "error_i18n": "typeOfRegistrableAccountNotMatch",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )
           
            # Create new questionnaire object
            running_id = (
                questionnaire_v2.objects.latest("id").id + 1
                if questionnaire_v2.objects.exists()
                else 1
            )
            questionnaire_obj = questionnaire_v2(pk=running_id)

            # Format doctor_partner_id_ from Array MultiSelect to String at index 0
            doctor_partner_id_list = data["doctor_partner_id"]
            if doctor_partner_id_list and len(doctor_partner_id_list) > 0:
                doctor_partner_id = doctor_partner_id_list[0]
            else:
                doctor_partner_id = None

            # Create new lab_test object
            lab_test_obj = lab_test(
                # Data from qr_table, batch
                tube_id=qrcode_obj.id,
                hash_code=qrcode_obj.hash_code,
                test_package=qrcode_obj.test_package,
                last_sample_collect_allow_date=qrcode_obj.last_sample_collect_allow_date,
                exp_date=batch_obj.exp_date,
                # Data from custom_user
                custom_user=custom_user_obj,
                nationality=custom_user_obj.nationality,
                title=custom_user_obj.title,
                first_name=custom_user_obj.first_name,
                last_name=custom_user_obj.last_name,
                middle_name=custom_user_obj.middle_name,
                dob=custom_user_obj.dob,
                age=custom_user_obj.age_at_reg,
                gender=custom_user_obj.gender,
                religion=custom_user_obj.religion,
                bmi=custom_user_obj.bmi,
                weight=custom_user_obj.weight,
                height=custom_user_obj.height,
                inter_call_code=custom_user_obj.inter_call_code,
                mobile=custom_user_obj.mobile,
                pref_lang=custom_user_obj.pref_lang,
                identification_card_number=custom_user_obj.identification_card_number,
                abnormalities=custom_user_obj.abnormalities,
                have_abnormality=custom_user_obj.have_abnormality,
                have_underlying_disease=custom_user_obj.have_underlying_disease,
                underlying_diseases=custom_user_obj.underlying_diseases,
                # Data of coporate
                affiliate_id=affiliate_id,
                partner_id=partner_obj.id,
                lab_number=data["lab_number"],
                doctor_partner_id=doctor_partner_id,
                allow_notify_subject=partner_obj.A1_1_is_order_noti_from_modgut_to_partner_customer_allowed,
                delayed_day2notify_subject=partner_obj.A1_1_1_day2delay_send_report,
                # Etc.
                consent=current_active_consents.last(),
                questionnaire_v2=questionnaire_obj,
                register_date=date.today(),
            )

            # Save objects
            questionnaire_obj.save(using="db_3")
            lab_test_obj.save()

            # Update status in qr_table
            qrcode_obj.status = "REG"
            qrcode_obj.registered_custom_user_id = custom_user_obj.id
            qrcode_obj.registered_at = datetime.datetime.now()
            qrcode_obj.save()

            # TODO: send email G7-1
            if not settings.BYPASS_EXTERNAL_SERVICE:

                # check, does the partner receive notification from affiliate
                if partner_obj.B4_1_noti_from_affiliate_to_partner_required:

                    # partner recipient eamil
                    recipient_email = partner_obj.B4_2_noti_from_affiliate_to_partner_email
                    if (recipient_email == " ") or (recipient_email is None) or (recipient_email == ""):
                        recipient_email = partner_obj.primary_email

                    # assign recipient eamil
                    recipient = dict(id=None, partner=partner_obj.id, email=recipient_email)

                    # query affiliate object  
                    affiliate_obj = affiliate.objects.get(id=lab_test_obj.affiliate_id)
                    
                    # send notification email to Partner (G7-1)
                    send_email_corp(
                        mail_template_no        = 'G7-1',
                        recipient_email_list    = [recipient],
                        pref_lang               = partner_obj.B1_email_notification_language,
                        sender_id               = request.user.id,
                        affiliate_customer_hn   = affiliate_customer.objects.get(customer_id=lab_test_obj.custom_user.user_id_id).hn,
                        affiliate_name          = affiliate_obj.name_en if partner_obj.B1_email_notification_language == "english" else affiliate_obj.name_th,
                        partner_name            = partner_obj.name_en if partner_obj.B1_email_notification_language == "english" else partner_obj.name_th,
                        lab_test_kit_code       = lab_test_obj.hash_code,
                        customer_title          = lab_test_obj.title,
                        customer_first_name     = lab_test_obj.first_name,
                        customer_middle_name    = lab_test_obj.middle_name,
                        customer_last_name      = lab_test_obj.last_name,
                    )

            logging.info(
                f"user({request.user}) was successfully registering new test kit with hash_code({qrcode_obj.hash_code}) for customer({data['id']})."
            )
            return JsonResponse({"message": "OK"})

        except CustomErrorAsDict as e:
            logging.error(f"Error occured while registering new test kit: {str(e)}")
            return JsonResponse(
                {
                    "error": e.message,
                    "error_i18n": e.i18n_message,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            logging.error(f"Error occured while registering new test kit: {str(e)}")
            return JsonResponse(
                {
                    "error": "Error occured while registering new test kit",
                    "error_i18n": "registerNewTestKit",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class RegisteredKit(APIView):

    def get(self, request):
        """
        Check if a test kit is already registered
        """
        try:
            # Get registered test kit from D3:lab_test
            hash_code = request.GET.get("hash_code", None)
            is_already_registered = lab_test.objects.filter(
                hash_code=hash_code
            ).exists()

            logging.info(
                f"user({request.user}) was checking if test kit with hash_code({hash_code}) is already registered."
            )
            if not is_already_registered:
                return JsonResponse({"message": "OK"}, status=status.HTTP_200_OK)
            else:
                return JsonResponse(
                    {
                        "error": "This hash code is already registered",
                        "error_i18n": "hashCodeAlreadyRegistered",
                        "key": "hashCodeAlreadyRegistered",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

        except Exception as error:
            # logging.error(
            #     f"Error occured while checking if test kit (hash_code: {hash_code}) is already registered: {str(error)}"
            # )
            logging.error(
                f"user({request.user}) failed to check if test kit is already registered: Error occured, {str(error)}."
            )
            return JsonResponse(
                {
                    "error": "Error occured while checking if test kit is already registered",
                    "error_i18n": "checkTestKitRegistered",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class RegisteredKitList(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        Get a list of registered kits of all or a specific customers depending on the query parameters
        @params customer_id     OPTIONAL    ID of specific customer
        """
        try:
            # Get a list of registered kits
            # * If requester belong to admin (belong_admin_unit) then get all kits with related `partner_id`,
            # * otherwise get kits with related `affiliate_id` and `partner_id` of requester
            partner_id = request.user.partner_id
            affiliate_id = request.user.affiliate_id
            if request.user.belong_admin_unit:
                lab_test_objs = lab_test.objects.filter(partner_id=partner_id)
            else:
                lab_test_objs = lab_test.objects.filter(
                    partner_id=partner_id, affiliate_id=affiliate_id
                )

            # Filter by customer in-care for user with doctor role only
            if is_exactly_doctor(request.user):
                lab_test_objs = lab_test_objs.filter(doctor_partner_id=request.user.id)

            # Filter by `customer_id` if provided
            customer_id = request.GET.get("customer_id", None)
            if customer_id:

                # Check if the customer is an active client of the partner
                is_active_client = check_active_client(customer_id)
                if not is_active_client:
                    logging.error(
                        f"Cannot get consent info: Customer (id:{customer_id}) is not an active client of the partner."
                    )
                    return JsonResponse(
                        {
                            "error": "Customer is not an active client of the partner.",
                            "error_i18n": "isNotActiveClient",
                        },
                        status=status.HTTP_404_NOT_FOUND,
                    )

                lab_test_objs = lab_test_objs.filter(custom_user__user_id=customer_id)

            #################################
            # Serialize data
            #################################

            # Serialize data and filter serialized data by search query and limit
            data_fields = ["lab_number", "hash_code", "hn", "f_first_name", "f_middle_name", "f_last_name", "affiliate", "location", "status", "f_register_date"]
            limit = get_limit(request)
            lab_test_serialized_data = []
            for lab_test_obj in lab_test_objs:
                test_order_obj = test_order.objects.filter(
                    test_kit_code=lab_test_obj.hash_code
                ).first()
                affiliate_customer_obj = affiliate_customer.objects.filter(
                    affiliate=lab_test_obj.affiliate_id,
                    customer_id=lab_test_obj.custom_user.user_id_id,
                ).first()
                data = TestKitRegisteredListSerializer(
                    lab_test_obj,
                    context={
                        "test_order_obj": test_order_obj,
                        "affiliate_customer_obj": affiliate_customer_obj,
                    },
                ).data
                # Filter by search query
                if filter_by_parts_single(data, request, data_fields):
                    lab_test_serialized_data.append(data)
                # Check if the serialized data is already enough
                if limit != -1 and len(lab_test_serialized_data) >= limit:
                    break

            logging.info(
                f"user({request.user}) was searching registered kits of customer and return {len(lab_test_serialized_data)} rows."
            )
            return JsonResponse(lab_test_serialized_data, safe=False)

        except Exception as e:
            logging.error(
                f"user({request.user}) failed to get registered kits: Error occured, {str(e)}."
            )
            return JsonResponse(
                {
                    "error": "Error occured while getting registered kits",
                    "error_i18n": "getRegisteredKits",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class KitInfo(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        Get test kit information (mykit, test_order, user_profile)
        @params hash_code   REQUIRED    Hash code of the test kit
        """
        hash_code = request.GET.get("hash_code", None)

        try:
            # Get test kit information
            # * If requester belong to admin (belong_admin_unit) then get all kits with related `partner_id`,
            # * otherwise get kits with related `affiliate_id` and `partner_id` of requester
            partner_id = request.user.partner_id
            affiiate_id = request.user.affiliate_id
            if request.user.belong_admin_unit:
                lab_test_obj = get_object_or_404(
                    lab_test, hash_code=hash_code, partner_id=partner_id
                )
            else:
                lab_test_obj = get_object_or_404(
                    lab_test,
                    hash_code=hash_code,
                    partner_id=partner_id,
                    affiliate_id=affiiate_id,
                )

                # Filter by customer in-care for user with doctor role only
                if is_exactly_doctor(request.user):
                    if lab_test_obj.doctor_partner_id != request.user.id:
                        raise Http404

            # Serialize data
            affiliate_obj = affiliate.objects.filter(
                id=lab_test_obj.affiliate_id
            ).first()
            lab_test_related_info_data = TestKitRelatedInfoSerializer(
                lab_test_obj, context={"affiliate_obj": affiliate_obj}
            ).data

            logging.info(
                f"user({request.user}) was getting test kit information of hash_code({hash_code})."
            )
            return JsonResponse(lab_test_related_info_data)

        except Http404:
            logging.error(
                f"user({request.user}) failed to get test kit information: Invalid hash_code({hash_code})."
            )
            return JsonResponse(
                {"error": "Invalid hash code", "error_i18n": "invalidHashCode"},
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as e:
            logging.error(
                f"user({request.user}) failed to get test kit information: Error occured, {str(e)}."
            )
            return JsonResponse(
                {
                    "error": "Error occured while getting test kit information",
                    "error_i18n": "getTestKitInfo",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
