import random
import string
from datetime import datetime, timedelta
from config import settings


def generate_percentage_coupon():
    discount = random.choice(settings.discount_list)
    code = "SAVE" + ''.join(
        random.choices(string.ascii_uppercase + string.digits, k=5)
    )

    expiry_date = datetime.now() + timedelta(
        days=settings.DEFAULT_COUPON_VALIDITY_DAYS
    )

    return {
        "type": "percentage",
        "code": code,
        "discount": discount,
        "valid_till": expiry_date.strftime("%Y-%m-%d")
    }


def generate_b1g1_coupon():
    code = "B1G1" + ''.join(
        random.choices(string.ascii_uppercase + string.digits, k=4)
    )

    expiry_date = datetime.now() + timedelta(
        days=settings.DEFAULT_COUPON_VALIDITY_DAYS
    )

    return {
        "type": "b1g1",
        "code": code,
        "valid_till": expiry_date.strftime("%Y-%m-%d")
    }


def generate_free_shipping():
    code = "FREESHIP" + ''.join(
        random.choices(string.ascii_uppercase + string.digits, k=4)
    )

    expiry_date = datetime.now() + timedelta(
        days=settings.DEFAULT_COUPON_VALIDITY_DAYS
    )

    return {
        "type": "free_shipping",
        "code": code,
        "valid_till": expiry_date.strftime("%Y-%m-%d")
    }
