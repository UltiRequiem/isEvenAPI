from functools import cache

import requests
from retry import retry

API_URL = "https://api.isevenapi.xyz/api/iseven"


@cache
@retry(requests.ConnectionError, tries=3, delay=2)
def raw_request(number: int):
    r = requests.get(f"{API_URL}/{number}", timeout=10)

    if r.status_code == requests.codes.ok:
        return r.json()
    else:
        raise Exception(r.json()["error"])


def is_even(number: int) -> bool:
    """
    Returns if it is even.
    """
    return raw_request(number)["iseven"]


def is_odd(number: int) -> bool:
    """
    Returns if it is odd.
    """
    return not is_even(number)


def advertisement() -> str:
    """
    Returns an ad.
    """
    return raw_request(2)["ad"]


# Old misspelled name, kept so existing code keeps working.
adverstiment = advertisement
