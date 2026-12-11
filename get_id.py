
from datetime import datetime


def generate_date_time(value=None, date_for="callback"):
    if value is None:
        value = datetime.now()

    if not isinstance(value, datetime):
        raise TypeError("value must be a datetime object or None")

    if date_for == "callback":
        return value.strftime("%Y%m%d%H%M%S")

    if date_for == "checkout":
        return (
            value.strftime("%d%m%Y"),
            value.strftime("%H%M%S")
        )

    raise ValueError("date_for must be 'callback' or 'checkout'")


def generate_checkout_request_id(phone_suffix, unknown, date, time):
    if len(phone_suffix) != 9 or not phone_suffix.isdigit():
        raise ValueError("Phone suffix must be exactly 9 digits")

    if len(unknown) != 3 or not unknown.isdigit():
        raise ValueError("Unknown component must be exactly 3 digits")

    datetime.strptime(date + time, "%d%m%Y%H%M%S")

    return f"ws_CO_{date}{time}{unknown}{phone_suffix}"
