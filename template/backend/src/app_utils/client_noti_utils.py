# Import
from account.models     import user_display_role, User
from affiliate.models   import affiliate_customer

# Functions
def get_affiliation(requester_id, partner_obj):
    # query display role name
    display_role_name = user_display_role.objects.filter(user=requester_id).first().display_role.role.name

    # check display role
    if display_role_name == "Super Admin" or display_role_name == "Admin":
        return partner_obj.name_en if partner_obj.B1_email_notification_language == "english" else partner_obj.name_th

    else:
        affiliate_obj = User.objects.get(id=requester_id).affiliate
        return affiliate_obj.name_en if partner_obj.B1_email_notification_language == "english" else affiliate_obj.name_th
    
    
def dynamic_consent_case(customer_is_partner_customer, customer_has_active_consent, is_minor_customer, parent_is_partner_customer):
    # If the customer is a minor
    if is_minor_customer:
        # Cases where there is no active consent
        if not customer_has_active_consent:
            if customer_is_partner_customer and parent_is_partner_customer:
                return "case_c"
            elif customer_is_partner_customer:
                return "case_pc"
            elif parent_is_partner_customer:
                return "case_mc"
            else:
                return "case_pmc"
        # Cases where there is active consent
        else:
            if not customer_is_partner_customer:
                if parent_is_partner_customer:
                    return "case_m"
                else:
                    return "case_pm"
            elif not parent_is_partner_customer:
                return "case_p"

    # If the customer is an adult
    else:
        if customer_is_partner_customer:
            return "other_partner_w_consent" if customer_has_active_consent else "new"
        else:
            return "other_partner_w_consent" if customer_has_active_consent else "other_partner_wo_consent"
        

def prepare_recipient(requester, customer_obj, **kwargs):
    # assign notificatin language
    pref_lang = customer_obj.custom_user.notify_lang[:2].upper()

    if requester:

        # query partner and affiliate name
        if pref_lang == "TH":
            affiliate_name  = requester.user.affiliate.name_th
            partner_name    = requester.user.partner.name_th
        
        else:
            affiliate_name  = requester.user.affiliate.name_en
            partner_name    = requester.user.partner.name_en
        
        # recipient
        recipient = dict(
            id                      = None,
            partner                 = requester.user.partner.id,
            client_receiver         = customer_obj.custom_user.id,
            customer_title          = customer_obj.custom_user.title,
            customer_first_name     = customer_obj.custom_user.first_name,
            customer_middle_name    = customer_obj.custom_user.middle_name,
            customer_last_name      = customer_obj.custom_user.last_name,
            partner_name            = partner_name
        )
    
    else:
        # get staff object
        staff_obj = kwargs["staff_obj"]

        # query partner and affiliate name
        if pref_lang == "TH":
            affiliate_name  = staff_obj.affiliate.name_th
            partner_name    = staff_obj.partner.name_th
        
        else:
            affiliate_name  = staff_obj.affiliate.name_en
            partner_name    = staff_obj.partner.name_en
        
        # recipient
        recipient = dict(
            id                      = None,
            partner                 = staff_obj.partner.id,
            client_receiver         = customer_obj.custom_user.id,
            customer_title          = customer_obj.custom_user.title,
            customer_first_name     = customer_obj.custom_user.first_name,
            customer_middle_name    = customer_obj.custom_user.middle_name,
            customer_last_name      = customer_obj.custom_user.last_name,
            partner_name            = partner_name
        )

    # recipient parent data
    if customer_obj.parent:
        parent = dict(
            parent_title        = customer_obj.parent.custom_user.title,
            parent_first_name   = customer_obj.parent.custom_user.first_name,
            parent_middle_name  = customer_obj.parent.custom_user.middle_name,
            parent_last_name    = customer_obj.parent.custom_user.last_name
        )

        recipient = recipient | parent
    
    return pref_lang, partner_name, affiliate_name, recipient