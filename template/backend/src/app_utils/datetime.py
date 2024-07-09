from django.utils import timezone
import pytz
from datetime import datetime

def convert_date(full_datetime_string):
    """
    Convert full datetime string to datetime in timezone 'Asia/Bangkok'
    @param full_datetime_string: Full datetime string in ISO format
    """
    # Parse the datetime string to a datetime object
    try:
        utc_datetime = datetime.strptime(full_datetime_string, "%Y-%m-%dT%H:%M:%S.%fZ")
    except:
        utc_datetime = datetime.strptime(full_datetime_string, "%Y-%m-%d")
    
    # Make it timezone-aware in UTC
    utc_datetime = utc_datetime.replace(tzinfo=pytz.utc)
    
    # Convert to 'Asia/Bangkok' timezone
    bangkok_datetime = utc_datetime.astimezone(timezone.get_default_timezone())
    
    return bangkok_datetime
