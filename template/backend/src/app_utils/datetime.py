import pytz
from datetime import datetime


def convert_date(full_datetime_string):
    """
    Try to convert full datetime string to date, otherwise convert date string to date
    @param full_datetime_string  Full datetime string
    """
    try:
        return pytz.utc.localize(
            datetime.strptime(full_datetime_string, "%Y-%m-%dT%H:%M:%S.%fZ")
        ).date()
    except:
        return pytz.utc.localize(
            datetime.strptime(full_datetime_string, "%Y-%m-%d")
        ).date()
