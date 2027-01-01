"""Connect only to the hardware that matches your team's Connection Card."""
import legoeducation as le

import settings


def connect(device_class):
    """Return a device of this class. Check `.connected` before using it."""
    if not settings.CARD_COLOR or not settings.CARD_SERIAL:
        raise SystemExit("Put your Connection Card colour and number in settings.py first.")
    colour = getattr(le, f"LEGO_COLOR_{settings.CARD_COLOR.upper()}", None)
    if colour is None:
        raise SystemExit(f"Unknown card colour in settings.py: {settings.CARD_COLOR!r}")
    device = device_class()
    device.connect(card_color=colour, card_serial=settings.CARD_SERIAL)
    return device
