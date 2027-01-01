"""Connect only to the hardware on your team's Connection Cards."""
import json
import logging
from pathlib import Path

import legoeducation as le

CARDS_FILE = Path(__file__).parent.parent / "cards.json"  # written by `pixi run setup`
COLOURS = ("GREEN", "BLUE", "RED", "ORANGE", "YELLOW", "AZURE", "PURPLE", "MAGENTA")


def load_cards():
    if not CARDS_FILE.exists():
        raise SystemExit("No Connection Card saved yet. Run: pixi run setup")
    return json.loads(CARDS_FILE.read_text())


def save_cards(cards):
    CARDS_FILE.write_text(json.dumps(cards, indent=2) + "\n")


def connect(device_class, cards=None):
    """Try each of your cards in turn. Check `.connected` on the result.

    A card that works is moved to the front, so the next connection is quicker.
    """
    cards = cards or load_cards()
    for card in list(cards):
        device = device_class()
        # The library warns on every card that does not match, using colour numbers.
        device.logger.setLevel(logging.ERROR)
        colour = getattr(le, f"LEGO_COLOR_{card['colour']}")
        device.connect(card_color=colour, card_serial=card["number"])
        if device.connected:
            print(f"{device_class.__name__}: using the {card['colour']} card {card['number']}")
            if card != cards[0]:
                save_cards([card] + [other for other in cards if other != card])
            break
    return device
