"""Ask for this kit's Connection Cards, save them, and check what connects."""
import legoeducation as le

import kit

# First letters are all different: g b r o y a p m
LETTERS = {colour[0]: colour for colour in kit.COLOURS}


def ask_cards():
    print("Enter your Connection Cards (up to two). With only one, press Enter on the second colour.")
    print("Colours:", ", ".join(f"{k.lower()} = {v.lower()}" for k, v in LETTERS.items()))
    cards = []
    while len(cards) < 2:
        colour = input(f"\nCard {len(cards) + 1} colour letter: ").strip().upper()
        colour = LETTERS.get(colour, colour)  # full names work too
        if not colour:
            if cards:
                return cards
            print("Enter at least one card.")
            continue
        if colour not in kit.COLOURS:
            print("That is not one of the letters above.")
            continue
        number = input(f"Card {len(cards) + 1} number: ").strip()
        if not (number.isascii() and number.isdigit()):
            print("The number should be digits only. Try that card again.")
            continue
        cards.append({"colour": colour, "number": number})
    return cards


def main():
    try:
        cards = ask_cards()
    except (KeyboardInterrupt, EOFError):
        raise SystemExit("\nSetup cancelled. Nothing was changed.")
    kit.save_cards(cards)
    print(f"\nSaved to {kit.CARDS_FILE.name}. Switch your devices on. Checking, nothing will move...\n")
    import test_kit  # noqa: F401  (runs the check)


if __name__ == "__main__":
    main()
