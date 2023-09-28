from user_account.models import customer
from user_profile.models import custom_user

def update_user_data(id, data, on_kit_registration=False):
    """
    Update user data in d3: account_user, custom_user
    @param id           The id using in d3:account_user
    @param data                 The data to be updated
    @param on_kit_registration  True if the data is from kit registration, False otherwise
    """
    # Get customer, custom_user object
    customer_objs = customer.objects.filter(id=id)
    custom_user_objs = custom_user.objects.filter(user_id=id)
    if len(customer_objs) == 0 or len(custom_user_objs) == 0:
        return False
    customer_obj = customer_objs[0]
    custom_user_obj = custom_user_objs[0]

    # Update customer data
    if on_kit_registration:
        # * on_kit_registration will update:
        # * title, first_name, middle_name, last_name, religion, weight, height, bmi, inter_call_code, mobile
        # d3: account_user
        customer_obj.title = data['title']
        customer_obj.first_name = data['first_name']
        customer_obj.middle_name = data['middle_name']
        customer_obj.last_name = data['last_name']
        # d3: custom_user
        custom_user_obj.title = data['title']
        custom_user_obj.first_name = data['first_name']
        custom_user_obj.middle_name = data['middle_name']
        custom_user_obj.last_name = data['last_name']
        custom_user_obj.religion = data['religion']
        custom_user_obj.weight = data['weight']
        custom_user_obj.height = data['height']
        custom_user_obj.bmi = data['bmi']
        custom_user_obj.inter_call_code = data['inter_call_code']
        custom_user_obj.mobile = data['mobile']
        # d3: custom_user (Health Data)
        custom_user_obj.have_underlying_disease = data['have_underlying_disease']
        custom_user_obj.have_abnormality = data['have_abnormality']
        custom_user_obj.underlying_diseases = data['underlying_diseases']
        custom_user_obj.other_underlying_diseases = data['other_underlying_diseases']
        custom_user_obj.abnormalities = data['abnormalities']
        custom_user_obj.other_abnormalities = data['other_abnormalities']
    else:
        # * Otherwise, update:
        # * 
        # TODO: Update all customer data
        pass

    # Save changes
    customer_obj.save(using='db_3')
    custom_user_obj.save(using='db_3')

    return {
        'customer_obj': customer_obj,
        'custom_user_obj': custom_user_obj
    }
