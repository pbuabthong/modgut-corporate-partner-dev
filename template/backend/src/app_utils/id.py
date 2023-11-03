
def generate_id(prefix, dest_model):
  """
  Create new id for new record in dest_model
  """
  # Get last id
  last_id = dest_model.objects.last().id
  # Get last id number split by prefix
  splitted = last_id.split(prefix)
  last_id_number = 0 if len(splitted) == 1 else int(splitted[1])
  # Generate new id
  new_id = prefix + str(last_id_number + 1)
  return new_id