"""Desktop keyboard shim for the GoKart prototype."""

from time import sleep
from ti_draw import _poll_key


def get_key(wait):
    if wait:
        return wait_key()
    key = _poll_key()
    if not key:
        sleep(0.005)
    return key


def wait_key():
    while True:
        key = get_key(0)
        if key:
            return key
