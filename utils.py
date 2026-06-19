from datetime import datetime
from timedelta import timedelta

def registration_closed(match):

    return datetime.now() >= (
        match.match_datetime -
        timedelta(hours=12)
    )

def match_completed(match):

    return datetime.now() > (
        match.match_datetime
    )