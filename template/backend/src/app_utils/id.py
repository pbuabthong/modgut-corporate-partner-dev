def generate_id(prefix, dest_model):
    """
    Create new id for new record in dest_model
    """
    # Get last id
    try:
        last_id = dest_model.objects.filter(id__contains=prefix).order_by('id').last().id
        # Get last id number split by prefix
        splitted = last_id.split(prefix)
        last_id_number = 0 if len(splitted) == 1 else int(splitted[1])
    except Exception:
        last_id_number = 0
    # Generate new id
    new_number = last_id_number + 1
    new_id = prefix + str(new_number).zfill(3)
    return new_id
