from datetime import date, datetime

def check_changes(current, incoming, deep=False, except_id=False):
    """
    Check for changes in user data
    @param current  The current data
    @param incoming The incoming data
    @return True if changes are found, False otherwise
    """
    changed = False
    for key in current.keys():
        # Skip id field if except_id is True
        if except_id and key == 'id':
            continue
        # Skip if incoming data does not have the key
        elif key not in incoming.keys():
            continue
        # Check for changes in deep level
        elif deep and isinstance(current[key], dict):
            changed = check_changes(current[key], incoming[key], deep=True)
            if changed:
                break
        # Convert to string before comparison for type of [date, datetime]
        elif isinstance(current[key], (date, datetime)):
            if str(current[key]) != str(incoming[key]):
                changed = True
                break
        # Check for changes in shallow level
        elif current[key] != incoming[key]:
            changed = True
            break

    return changed