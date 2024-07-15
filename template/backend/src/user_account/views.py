from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_protect
from django.utils.decorators import method_decorator
from django.utils.timezone import make_aware

from authentication.decorators import permission_required

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from customer.models import register_with_partner
from consents.models import consent
from user_account.models import customer, parental_history
from user_profile.models import custom_user, address, account_setting
from affiliate.models import affiliate_customer
from mykits.models import lab_test

from .utils import check_active_client, generate_username_randstr
from app_utils.datetime import convert_date
from app_utils.client_noti_utils import prepare_recipient
from app_utils.send_email_partner import send_email_corp
from app_utils.send_sms_partner import send_sms_corp
from app_utils.encode import hash_route_to_view_pdf_consent
from consents.utils.encrypt import system_process_and_encrypt_pdf
from consents.utils.consent import (
    reg_partner_adult_create_pdf,
    reg_partner_minor_create_pdf,
)

from user_account.serializers import (
    AffiliateCustomerDetailedSerializer,
    UserInfoSerializer,
    UserBasicInfoSerializer,
    ExistingUserSerializer,
)

from app_utils.error import (
    CustomErrorAsDict,
    ValidationError,
    make_i18n_keyword,
)
from app_utils.changes import check_changes
from app_utils.query_request import filter_by_parts_single, get_limit
from account.utils import is_exactly_doctor
from .utils import (
    check_unique_identification_card_number,
    update_customer_data,
    get_existing_customers,
    check_existing_hn,
)

from .validators import validate_customer_data

from datetime import datetime, date

import logging
import random

logging = logging.getLogger(__name__)
LIST_PROTECTED_PDF_PWD = settings.LIST_PROTECTED_PDF_PWD


class UserList(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get list of customers
        """
        try:
            # Get a list of customers under current user's affiliate
            # * If requester belong to admin (belong_admin_unit) then get all customers,
            # * otherwise get customers under requester's affiliate
            if request.user.belong_admin_unit:
                affiliate_customer_objs = affiliate_customer.objects.filter(
                    affiliate__partner=request.user.partner_id
                )
            else:
                affiliate_customer_objs = affiliate_customer.objects.filter(
                    affiliate=request.user.affiliate_id
                )

            # Filter by specific affiliate id
            affiliate_id = request.GET.get("affiliate_id")
            if affiliate_id:
                affiliate_customer_objs = affiliate_customer_objs.filter(
                    affiliate_id=affiliate_id
                )

            # Filter by customer in-care for user with doctor role only
            if is_exactly_doctor(request.user):
                customer_ids = list(
                    set(
                        list(
                            lab_test.objects.filter(
                                doctor_partner_id=request.user.id
                            ).values_list("custom_user__user_id_id", flat=True)
                        )
                    )
                )
                affiliate_customer_objs = affiliate_customer_objs.filter(
                    customer_id__in=customer_ids
                )

            # Filter out parent profile
            include_parent = request.GET.get("include_parent")
            if not include_parent:
                affiliate_customer_objs = affiliate_customer_objs.exclude(hn="")

            # Filter out the customer that is not an active client of this partner
            active_customer_ids = register_with_partner.objects.filter(
                partner_id=settings.PARTNER_ID, clientship_status="active"
            ).values_list("customer_id", flat=True)
            affiliate_customer_objs = affiliate_customer_objs.filter(
                customer_id__in=active_customer_ids
            )

            #################################
            # Serialize data
            #################################

            # Batch the customer queries
            affiliate_customer_ids = list(
                affiliate_customer_objs.values_list("customer_id", flat=True)
            )
            customer_objs = customer.objects.filter(id__in=affiliate_customer_ids)
            customers = {obj.id: obj for obj in customer_objs}
            custom_user_objs = custom_user.objects.filter(user_id__in=affiliate_customer_ids)
            custom_users = {obj.user_id_id: obj for obj in custom_user_objs}

            # Serialize data and filter serialized data by search query and limit
            data_fields = [
                "hn",
                "first_name",
                "middle_name",
                "last_name",
                "affiliate",
                "number_of_registered_kit",
                "status",
                "account_type"
            ]

            limit = get_limit(request)
            affiliate_customer_serialized_data = []
            for affiliate_customer_obj in affiliate_customer_objs:
                data = AffiliateCustomerDetailedSerializer(
                    affiliate_customer_obj, context={"customers": customers, "custom_users": custom_users}
                ).data
                # Filter by search query
                if filter_by_parts_single(data, request, data_fields):
                    affiliate_customer_serialized_data.append(data)
                # Check if the serialized data is already enough
                if limit != -1 and len(affiliate_customer_serialized_data) >= limit:
                    break

            logging.info(
                f"user '{request.user}' was searching customer list and return {len(affiliate_customer_serialized_data)} rows."
            )
            return JsonResponse(affiliate_customer_serialized_data, safe=False)

        except Exception as e:
            logging.error(e)
            return JsonResponse(
                {
                    "error": "Error occured while getting list of customers",
                    "error_i18n": "getCustomerList",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class ExistingUser(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    @method_decorator(permission_required("create_customer"))
    def post(self, request):
        """
        Get any users those match identification_card_number or first_name and last_name
        """
        identification_card_number = request.data.get("identification_card_number")
        first_name = request.data.get("first_name")
        last_name = request.data.get("last_name")

        # Get all customers that is not minor and have some identifier field
        related_customers = get_existing_customers(
            identification_card_number, first_name, last_name
        )

        related_customers = ExistingUserSerializer(
            related_customers, many=True, context={"request": request}
        )

        logging.info(
            f"user '{request.user}' was searching existing users those match identification_card_number or first_name and last_name."
        )
        return JsonResponse(related_customers.data, safe=False)


class User(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get customer information by id
        """
        id = request.GET.get("id")
        if not id:
            logging.error(
                f"requester({request.user}) cannot get the customer information. Missing customer id."
            )
            return JsonResponse(
                {"error": "Missing customer id", "error_i18n": "missingCustomerId"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            # Get customer information
            customer_obj = customer.objects.get(id=id)

            # Check if customer is an active client of this partner
            is_active_client = check_active_client(id)
            if is_active_client:
                # Return customer information
                customer_data = UserInfoSerializer(
                    customer_obj, context={"request": request}
                ).data
            else:
                # Return customer information with limited fields
                custom_user_obj = get_object_or_404(custom_user, user_id_id=id)
                customer_data = UserBasicInfoSerializer(
                    customer_obj,
                    context={
                        "custom_user_obj": custom_user_obj,
                        "affiliate_id": request.user.affiliate_id,
                    },
                ).data
                logging.info(
                    f"requester({request.user}) try to get the customer({id}) information. Customer is not an active client of this partner and return basic information instead."
                )

            logging.info(
                f"requester({request.user}) was searching customer(id: {id}) information."
            )
            return JsonResponse(customer_data, safe=False)
        except Exception as e:
            logging.error(
                f"requester({request.user}) cannot get the customer({id}) information: {e}"
            )
            return JsonResponse(
                {
                    "error": "Error occured while getting customer information",
                    "error_i18n": make_i18n_keyword(str(e)),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    @method_decorator(permission_required("create_customer"))
    def post(self, request):
        """
        Create new customer account
        """

        # Prepare incoming flags
        __is_parent_profile = request.data.get("__is_parent_profile", False)

        # Prepare incoming data
        hn = request.data.get("hn", "")
        nationality = request.data.get("nationality")
        identification_card_number = request.data.get("identification_card_number")
        pref_lang = request.data.get("pref_lang")
        notify_lang = request.data.get("notify_lang")
        title = request.data.get("title")
        first_name = request.data.get("first_name")
        middle_name = request.data.get("middle_name")
        last_name = request.data.get("last_name")
        dob = request.data.get("dob") or None
        age_at_reg = request.data.get("age_at_reg")
        gender = request.data.get("gender")
        religion = request.data.get("religion")
        weight = request.data.get("weight")
        height = request.data.get("height")
        bmi = request.data.get("bmi")
        inter_call_code = request.data.get("inter_call_code")
        mobile = request.data.get("mobile")
        have_underlying_disease = request.data.get("have_underlying_disease")
        have_abnormality = request.data.get("have_abnormality")
        underlying_diseases = request.data.get("underlying_diseases")
        abnormalities = request.data.get("abnormalities")
        other_underlying_diseases = request.data.get("other_underlying_diseases")
        other_abnormalities = request.data.get("other_abnormalities")
        parent_id = request.data.get("parent_id")
        if parent_id is not None:
            relation = request.data.get("relation").upper()
        else:
            relation = None

        # Format / Calculate data
        username = generate_username_randstr(request.user.partner.id)

        # Try to convert full datetime string to date, otherwise convert date string to date
        if dob:
            dob = convert_date(dob)

        try:
            # Validate current user has affiliate
            if not request.user.affiliate:
                raise CustomErrorAsDict(
                    {
                        "error": "Current user has no affiliate",
                        "error_i18n": "currentUserHasNoAffiliate",
                    }
                )

            # Check if identification card number is already used
            # * If exists, validate incoming data and update customer information
            if not check_unique_identification_card_number(identification_card_number):
                # Get existing customer account perfectly matched with identification_card_number
                related_customer = get_existing_customers(
                    identification_card_number, first_name, last_name
                ).first()

                # Check the first name and last name of the existing customer to be perfectly matched
                if (
                    related_customer.first_name != first_name
                    or related_customer.last_name != last_name
                ):
                    raise ValidationError("Identification card number is already used")

                # Validate incoming data
                validate_customer_data(
                    data=request.data,
                    affiliate_id=request.user.affiliate_id,
                    exclude_id=related_customer.id,
                )

                customer_account_user = customer.objects.get(id=related_customer.id)

            # * Otherwise, create new customer account
            else:
                # Validate incoming data
                validate_customer_data(
                    data=request.data, affiliate_id=request.user.affiliate_id
                )

                # Set None if empty for some fields
                religion = religion if religion else None

                if __is_parent_profile:
                    have_abnormality = None
                    have_underlying_disease = None

                # Create new d3:account_user
                customer_account_user = customer(
                    username=username,
                    first_name=first_name,
                    middle_name=middle_name,
                    last_name=last_name,
                    date_joined=make_aware(datetime.now()),
                    system_created_acc="partner",
                    allow_edit_by_third_party=True,
                    parent_id=parent_id,
                    relation=relation,
                    password="!" # Set no-password for new customer
                )

                # Create new d3:custom_user
                customer_custom_user = custom_user(
                    role_id_id=1,
                    user_id=customer_account_user,
                    nationality=nationality,
                    identification_card_number=identification_card_number,
                    pref_lang=pref_lang,
                    notify_lang=notify_lang,
                    title=title,
                    first_name=first_name,
                    middle_name=middle_name,
                    last_name=last_name,
                    dob=dob,
                    age_at_reg=age_at_reg,
                    gender=gender,
                    religion=religion,
                    weight=weight,
                    height=height,
                    bmi=bmi,
                    inter_call_code=inter_call_code,
                    mobile=mobile,
                    # Health Data
                    have_underlying_disease=have_underlying_disease,
                    have_abnormality=have_abnormality,
                    underlying_diseases=underlying_diseases,
                    abnormalities=abnormalities,
                    other_underlying_diseases=other_underlying_diseases,
                    other_abnormalities=other_abnormalities,
                )

                # Create new empty d3:address & d3:account_setting
                customer_address = address(custom_user_id=customer_custom_user)
                partner_config_A1_2 = request.user.partner.A1_2_is_market_noti_from_modgut_to_partner_customer_allowed
                customer_account_setting = account_setting(
                    account_user=customer_account_user,
                    is_market_noti_subscribed=partner_config_A1_2,
                )

                # Save all data
                customer_account_user.save()
                customer_custom_user.save()
                customer_address.save()
                customer_account_setting.save()

                # First Registration : Create reg_partner PDF
                try:
                    # Create Reg Partner PDF for Adult and Minor customer
                    if parent_id is not None:
                        parent_custom_user = custom_user.objects.get(user_id=parent_id)
                        real_path = reg_partner_minor_create_pdf(
                            request,
                            customer_account_user.id,
                            customer_custom_user,
                            parent_custom_user,
                            "01",
                        )
                    else:
                        real_path = reg_partner_adult_create_pdf(
                            request,
                            customer_account_user.id,
                            customer_custom_user,
                            "01",
                        )

                    use_hash, key = hash_route_to_view_pdf_consent(real_path)
                    owner_pwd = LIST_PROTECTED_PDF_PWD[random.randint(0, 4)]

                    system_process_and_encrypt_pdf(
                        real_path=real_path,
                        folder_name="reg_partner",
                        customer_id=customer_account_user.id,
                        owner_pwd=owner_pwd,
                    )
                except Exception as error:
                    logging.error(
                        f"customer({customer_account_user.id}) failed while create and encrypting reg partner pdf: Error occurred, {error}."
                    )
                    return JsonResponse(
                        {
                            "error": "Internal server error.",
                            "error_i18n": "error500",
                            "info": str(error),
                        },
                        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    )

                # First Registration : Create customer_register_with_partner with clientship_status as active
                customer_register_with_partner = register_with_partner(
                    customer_id=customer_account_user.id,
                    partner=request.user.partner,
                    permission_requester=request.user,
                    permission_date=date.today().strftime("%Y-%m-%d"),
                    permission_provider=parent_id
                    if parent_id is not None
                    else customer_account_user.id,
                    hash_path=use_hash,
                    key=key,
                    protected_pwd=LIST_PROTECTED_PDF_PWD.index(owner_pwd),
                    real_path=real_path,
                    version=(
                        "TH01" if customer_custom_user.pref_lang == "thai" else "ENG01"
                    ),
                )
                customer_register_with_partner.save()

            # Check if customer is an affiliate customer
            affiliate_customer_objs = affiliate_customer.objects.filter(
                customer_id=customer_account_user.id,
                affiliate=request.user.affiliate,
            )
            is_already_affiliate_customer = affiliate_customer_objs.exclude(
                hn=""
            ).exists()
            if is_already_affiliate_customer:
                logging.error(
                    f"requester({request.user}) cannot create new customer account. Already have this customer in current affiliate."
                )
                return JsonResponse(
                    {
                        "error": "Already Have this customer in current affiliate",
                        "error_i18n": "alreadyHaveCustomerInAffiliate",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Create new d3:affiliate_customer if hn is not empty, otherwise update existing d3:affiliate_customer
            affiliate_customer_obj = affiliate_customer_objs.first()
            if not affiliate_customer_obj:
                affiliate_customer.objects.create(
                    hn=hn,
                    customer_id=customer_account_user.id,
                    affiliate_id=request.user.affiliate_id,
                )
            else:
                affiliate_customer_obj.hn = hn
                affiliate_customer_obj.save()

            # Check if customer is an active client of this partner
            is_register_with_partner_exist = register_with_partner.objects.filter(
                customer_id=customer_account_user.id, partner_id=settings.PARTNER_ID
            ).exists()
            is_active_client = check_active_client(customer_account_user.id)

            if not is_register_with_partner_exist and not is_active_client:
                customer_register_with_partner = register_with_partner(
                    customer_id=customer_account_user.id,
                    partner=request.user.partner,
                    clientship_status="unregistered",
                    permission_requester=request.user,
                    permission_method=None,
                    permission_destination=None,
                )
                customer_register_with_partner.save()

            # Return new customer information
            customer_data = UserInfoSerializer(
                customer_account_user, context={"request": request}
            ).data
            logging.info(
                f"user '{request.user}' was creating new customer (id: {customer_account_user.id})."
            )
            return JsonResponse(customer_data, safe=False)

        except ValidationError as e:
            logging.error(f"Cannot create a new customer account, invalid data: {e}")
            return JsonResponse(
                {"error": str(e), "error_i18n": make_i18n_keyword(str(e))},
                status=status.HTTP_400_BAD_REQUEST,
            )

        except CustomErrorAsDict as e:
            logging.error(f"Error occured on create a new customer account: {e}")
            return JsonResponse(
                {"error": e.error, "error_i18n": e.error_i18n},
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            logging.error(f"Cannot create a new customer account: {e}")
            return JsonResponse(
                {
                    "error": "Error occured while creating new customer",
                    "error_i18n": "createCustomer",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    @method_decorator(permission_required("edit_customer"))
    def put(self, request):
        """
        Update customer information
        @body   customer_obj (d3:account_user + d3:custom_user)
        """
        # Getting customer id to update
        id = request.data.get("id")
        if not id:
            return JsonResponse(
                {"error": "Missing customer id", "error_i18n": "missingCustomerId"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            customer_obj = customer.objects.get(id=id)

            # Check if customer is an active client of this partner
            is_active_client = check_active_client(id)
            if not is_active_client:
                logging.error(
                    f"requester({request.user}) has no permission to update customer({id}) information. Customer is not an active client of this partner."
                )
                return JsonResponse(
                    {
                        "error": "Customer is not an active client of this partner",
                        "error_i18n": "isNotActiveClient",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Check allow edit by third party
            if not customer_obj.allow_edit_by_third_party:
                return JsonResponse(
                    {
                        "error": "Customer does not allow edit by third party",
                        "error_i18n": "notAllowThirdPartyToEditCustomerData",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

        except customer.DoesNotExist:
            return JsonResponse(
                {
                    "error": "Customer does not exist",
                    "error_i18n": "customerDoesNotExist",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            data = request.data

            # Validate incoming data
            validate_customer_data(
                data=data, affiliate_id=request.user.affiliate_id, exclude_id=id
            )

            # If changes are found, update customer data and unconsent, otherwise go to next step
            custom_user_obj = get_object_or_404(custom_user, user_id=data["id"])
            changed = check_changes(
                custom_user_obj.__dict__, data, deep=True, except_id=True
            )
            if changed:
                update_customer_data(id=id, data=data)

            # If hn change
            affiliate_id = request.user.affiliate_id
            affiliate_customer_obj = get_object_or_404(
                affiliate_customer, customer_id=id, affiliate_id=affiliate_id
            )
            new_hn = data["hn"]
            if not new_hn == affiliate_customer_obj.hn:
                if check_existing_hn(new_hn, affiliate_id):
                    affiliate_customer_obj.hn = new_hn
                    affiliate_customer_obj.save()

            # Get current active consent
            current_active_consents = consent.objects.filter(
                user=data["id"], status="active"
            )
            require_reconsent = not current_active_consents.exists()

            logging.info(
                f"user '{request.user}' was updating customer(id: {id}) information. Re-consent: {require_reconsent}."
            )
            return JsonResponse(
                {
                    "message": f"customer({id}) information was updated.",
                    "key": ("noActiveConsent" if require_reconsent else None),
                }
            )

        except ValidationError as e:
            logging.error(f"Error occured on update customer information: {e}")
            return JsonResponse(
                {"error": str(e), "error_i18n": make_i18n_keyword(str(e))},
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            logging.error(f"Cannot update customer information: {e}")
            return JsonResponse(
                {
                    "error": "Error occured while getting customer information",
                    "error_i18n": "getCustomerInfo",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class Parent(APIView):
    def get(self, request):
        cid = request.query_params.get("cid", None)
        try:
            customer_obj = customer.objects.get(pk=cid)
        except customer.DoesNotExist:
            return JsonResponse(
                {
                    "error": "Customer does not exist",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            parent_obj = customer.objects.get(pk=customer_obj.parent.id)
        except customer.DoesNotExist:
            return JsonResponse(
                {
                    "error": "Parent does not exist",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        parent_obj = ExistingUserSerializer(parent_obj, context={"request": request})

        return JsonResponse(parent_obj.data, safe=False)

    @method_decorator(csrf_protect)
    @method_decorator(permission_required("edit_customer"))
    def post(self, request):
        # change to put route
        """
        Create customer parental-history (d3:user_account_parental_history)
        """
        # Get data
        cid = request.data.get("cid")
        pid = request.data.get("pid")
        relation = request.data.get("relation")

        # Validate customer
        try:
            customer_obj = customer.objects.get(id=cid)
            parent_obj = customer.objects.get(id=pid)
        except customer.DoesNotExist:
            logging.error(f"some data does not exist cid: {cid}, pid: {pid}")
            return JsonResponse(
                {
                    "error": "some data does not exist",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Validate parent
        if cid == pid:
            return JsonResponse(
                {
                    "error": "Parent and child must be different people.",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        if parent_obj.parent:
            return JsonResponse(
                {
                    "error": "Parent must be adult account",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            if (not customer_obj.parent == parent_obj) or (
                not customer_obj.relation == relation
            ):
                customer_obj.parent = parent_obj
                customer_obj.relation = relation
                customer_obj.save()

                # Get current active consent
                current_active_consents = consent.objects.filter(
                    user=customer_obj, status="active"
                )
                # Unconsent the current active consent
                if current_active_consents.exists():
                    current_active_consents.update(
                        status="archived",
                        withdrawn_at=make_aware(datetime.now()),
                        withdrawal_requester=request.user.id,
                    )

                logging.info(
                    f"customer({id}) parent was updated and consent was archived."
                )

            # ---------- Create Parental_history ----------
            try:
                # Check if there is any existing active parent
                existing_parent = parental_history.objects.filter(
                    child=customer_obj, status="active"
                ).first()

                if existing_parent:
                    # existing_parent is the same person with pid
                    if existing_parent.parent.id == parent_obj.id:
                        logging.info(
                            f"The existing parent {existing_parent.parent.first_name} "
                            f"{existing_parent.parent.middle_name} {existing_parent.parent.last_name} "
                            "is currently the active parent."
                        )

                    # Mark the existing active parent as inactive
                    existing_parent.status = "inactive"
                    existing_parent.recent_deactive_at = datetime.now()
                    existing_parent.save()
                    logging.info(
                        f"Deactivated parental {existing_parent.parent.first_name} "
                        f"{existing_parent.parent.middle_name} {existing_parent.parent.last_name} ({existing_parent.relation})."
                    )

                # Use get_or_create to handle reactivation or new parent
                new_parent, created = parental_history.objects.get_or_create(
                    child=customer_obj,
                    parent=parent_obj,
                    defaults={"relation": relation, "status": "active"},
                )

                if not created:
                    # Reactivate the existing parent
                    new_parent.status = "active"
                    new_parent.relation = relation
                    new_parent.save()

                logging.info(
                    f"Changed parental to {new_parent.parent.first_name} "
                    f"{new_parent.parent.middle_name} {new_parent.parent.last_name} ({new_parent.relation})."
                )

            except Exception as e:
                logging.error(f"Error updating parental history: {e}")

            # ---------- Create Praental_history (end) ----------

            # Send Email or SMS (G2-9)
            # * BYPASS-ABLE FOR DEVELOPMENT
            if not settings.BYPASS_EXTERNAL_SERVICE and existing_parent:
                # prepare recipient
                pref_lang, partner_name, affiliate_name, recipient = prepare_recipient(
                    requester=request, customer_obj=customer_obj
                )

                # previous parent name
                prev_parent = dict(
                    prev_parent_first_name=existing_parent.parent.first_name,
                    prev_parent_middle_name=existing_parent.parent.middle_name,
                    prev_parent_last_name=existing_parent.parent.last_name,
                )

                recipient = recipient | prev_parent

                try:
                    if not (existing_parent.parent.email is None):
                        # Send email to customer using celery
                        send_email_corp(
                            mail_template_no="G2-9",
                            recipient_email_list=[recipient],
                            pref_lang=pref_lang,
                            sender_id=request.user.id,
                            affiliate_name=affiliate_name,
                            partner_name=partner_name,
                            partner_domain_slug=request.user.partner.domain_slug,
                            destination=existing_parent.parent.email,
                        )

                    elif not (existing_parent.parent.account_mobile is None):
                        # Send SMS to customer using celery
                        recipient["id"] = existing_parent.parent.id
                        send_sms_corp(
                            mail_template_no="G2-9",
                            recipient=recipient,
                            pref_lang=pref_lang,
                            sender_id=request.user.id,
                            affiliate_name=affiliate_name,
                            destination=str(existing_parent.parent.account_mobile),
                            partner_name=partner_name,
                        )

                    else:
                        logging.info(
                            f"Customer or Parent of customer have no email address and account mobile."
                        )

                except Exception as e:
                    logging.error(f"Can't connect to RabbitMQ. {str(e)}")

            return JsonResponse(
                {
                    "message": f"Nothing Changed",
                }
            )

        except Exception as e:
            logging.error(f"Cannot update customer information: {e}")
            return JsonResponse(
                {
                    "error": "Error occured while update customer parent",
                    "error_i18n": "updateCustomerParent",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
