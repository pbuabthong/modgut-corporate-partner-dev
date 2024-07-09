from app_utils.datetime import convert_date
from customer.models import register_with_partner
from django.conf import settings
from django.db.models import Q
from consents.models import consent
from user_account.models import customer
from user_profile.models import custom_user
from affiliate.models import affiliate_customer
from django.contrib.auth import get_user_model
import random
import string

User = get_user_model()


def generate_username_randstr(partner_id):
    """
    Generate username from partner_id and random str
    """
    random_str = "".join(random.choices(string.ascii_lowercase + string.digits, k=4))
    username = f"partner_{partner_id}_{random_str}"
    users = User.objects.filter(username__contains=username)
    return f"{username}_{str(len(users)).zfill(3)}" if users else username


def update_customer_data(id, data, on_kit_registration=False, is_incomplete_profile=False):
    """
    Update user data in d3: account_user, custom_user and archive the current active consent
    @param id                   The id using in d3:account_user
    @param data                 The data to be updated
    @param affiliate_id         The affiliate_id of the requester
    @param on_kit_registration  True if the data is from kit registration, False otherwise
    """
    # Get customer, custom_user object
    customer_objs = customer.objects.filter(id=id)
    custom_user_objs = custom_user.objects.filter(user_id=id)
    if len(customer_objs) == 0 or len(custom_user_objs) == 0:
        return False
    customer_obj = customer_objs[0]
    custom_user_obj = custom_user_objs[0]

    # Check change on identification_card_number, title, first_name, middle_name, or last_name
    changes = [
        custom_user_obj.identification_card_number
        != data["identification_card_number"],
        custom_user_obj.title != data["title"],
        customer_obj.first_name != data["first_name"],
        customer_obj.middle_name != data["middle_name"],
        customer_obj.last_name != data["last_name"],
    ]
    require_reconsent = any(changes)

    try:
        # Update customer data
        # d3: account_user
        customer_obj.first_name = data["first_name"]
        customer_obj.middle_name = data["middle_name"]
        customer_obj.last_name = data["last_name"]
        # d3: custom_user
        custom_user_obj.title = data["title"]
        custom_user_obj.first_name = data["first_name"]
        custom_user_obj.middle_name = data["middle_name"]
        custom_user_obj.last_name = data["last_name"]
        custom_user_obj.gender = data["gender"]
        custom_user_obj.religion = data["religion"]
        custom_user_obj.weight = data["weight"]
        custom_user_obj.height = data["height"]
        custom_user_obj.bmi = data["bmi"]
        custom_user_obj.inter_call_code = data["inter_call_code"]
        custom_user_obj.mobile = data["mobile"]
        custom_user_obj.pref_lang = data["pref_lang"]
        # d3: custom_user (Health Data)
        custom_user_obj.have_underlying_disease = data["have_underlying_disease"]
        custom_user_obj.have_abnormality = data["have_abnormality"]
        custom_user_obj.underlying_diseases = data["underlying_diseases"]
        custom_user_obj.other_underlying_diseases = data["other_underlying_diseases"]
        custom_user_obj.abnormalities = data["abnormalities"]
        custom_user_obj.other_abnormalities = data["other_abnormalities"]

        # Additional update if if not registering kit or registering kit for incomplete profile
        is_kit_registration_for_incomplete_profile = on_kit_registration and is_incomplete_profile
        if not on_kit_registration or is_kit_registration_for_incomplete_profile:
            # d3: custom_user
            custom_user_obj.identification_card_number = data[
                "identification_card_number"
            ]
            custom_user_obj.dob = convert_date(data["dob"])
            custom_user_obj.age_at_reg = data["age_at_reg"]
            custom_user_obj.notify_lang = data["notify_lang"]

        # Save changes
        customer_obj.save()
        custom_user_obj.save()

        if require_reconsent:
            # Get current active consent
            current_active_consents = consent.objects.filter(
                user=data["id"], status="active"
            )
            # Unconsent the current active consent
            if current_active_consents.exists():
                current_active_consents.update(status="archived")

        return {"customer_obj": customer_obj, "custom_user_obj": custom_user_obj}

    except Exception as e:
        raise Exception(e)


def check_existing_hn(hn, affiliate_id, exclude_id=None):
    """
    Check if HN is already used
    @param hn               The HN to be validated
    @param affiliate_id     The affiliate_id of the requester
    """
    # Check if HN is already used in affiliate
    founds = affiliate_customer.objects.filter(affiliate=affiliate_id, hn=hn)
    if exclude_id:
        founds = founds.exclude(customer_id=exclude_id)
    if len(founds) > 0:
        return False
    return True


def check_unique_identification_card_number(
    identification_card_number, exclude_id=None
):
    """
    Check if identification_card_number is already used
    @param identification_card_number     The identification_card_number to be validated
    """
    # Check if identification_card_number is already used
    if identification_card_number is None:
        return False
    founds = custom_user.objects.filter(
        identification_card_number=identification_card_number
    )
    if exclude_id:
        founds = founds.exclude(user_id=exclude_id)
    if len(founds) > 0:
        return False
    return True


def get_existing_customers(identification_card_number, first_name, last_name):
    """
    Get existing customers that match the identification_card_number, first_name, and last_name
    """

    # Get all customers that is not minor and have some identifier field
    related_customers = customer.objects.filter(
        (
            # Matched by first_name and last_name or identification_card_number
            (
                (~Q(first_name="") & ~Q(first_name=None) & Q(first_name=first_name))
                & (~Q(last_name="") & ~Q(last_name=None) & Q(last_name=last_name))
            )
            | (
                ~Q(custom_user__identification_card_number="")
                & Q(custom_user__identification_card_number=identification_card_number)
            )
        )
    ).distinct()

    if identification_card_number:
        related_customers = related_customers.filter(
            custom_user__identification_card_number=identification_card_number
        )

    return related_customers


def check_contact_uniqueness(destination, channel, except_id=None):
    """
    Check if the destination is unique in the database
    @param destination: the destination to check
    @return: True if the destination is unique, False otherwise
    """
    is_unique = False
    if channel == "email":
        is_unique = (
            not customer.objects.filter(email=destination)
            .exclude(id=except_id)
            .exists()
        )
    elif channel == "mobile":
        is_unique = (
            not customer.objects.filter(account_mobile=destination)
            .exclude(id=except_id)
            .exists()
        )
    return is_unique


def check_contact_match_existing(user_id, destination, channel):
    """
    Check if the destination matches the existing contact of the user
    @param user_id: the user_id to check
    @param destination: the destination to check
    @param channel: the channel to check
    @return: True if the destination matches the existing contact of the user or user does not have the contact (null), False otherwise
    """
    # On contactless user, the contact is null, so it is considered as a match
    customer_obj = customer.objects.filter(id=user_id).first()
    if channel == "email":
        return True if customer_obj.email == None else customer_obj.email == destination
    elif channel == "mobile":
        return (
            True
            if customer_obj.account_mobile == None
            else customer_obj.account_mobile == destination
        )


def check_active_client(customer_id):
    """
    Check if customer is an active client of this partner
    """
    return register_with_partner.objects.filter(partner_id=settings.PARTNER_ID, customer_id=customer_id, clientship_status="active").exists()


def check_complete_profile(custom_user_obj: custom_user):
    """
    Check if the user has completed the profile.
    """

    ############################
    # Profile Validation
    ############################

    have_abnormality_some_true = custom_user_obj.have_abnormality and (
        all(map(lambda a: not a, custom_user_obj.abnormalities.values()))
        and not custom_user_obj.other_abnormalities
    )
    have_underlying_disease_some_true = custom_user_obj.have_underlying_disease and (
        all(map(lambda u: not u, custom_user_obj.underlying_diseases.values()))
        and not custom_user_obj.other_underlying_diseases
    )

    if (
        # Name/Identifier validation
        not custom_user_obj.title
        or not custom_user_obj.first_name
        or not custom_user_obj.last_name
        or not custom_user_obj.identification_card_number
        # Profile validation
        or not custom_user_obj.nationality
        or not custom_user_obj.nationality
        or not custom_user_obj.gender
        or not custom_user_obj.pref_lang
        or not custom_user_obj.notify_lang
        or not custom_user_obj.dob
        # Contact validation
        or not custom_user_obj.inter_call_code
        or not custom_user_obj.mobile
        # Health validation
        or have_abnormality_some_true
        or have_underlying_disease_some_true
    ):
        return False
    
    # ! No need to validate address for S2 because it is not required

    return True
