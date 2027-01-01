"""Print the Connection Cards saved on this computer."""
import kit

for place, card in enumerate(kit.load_cards(), start=1):
    print(f"Card {place}: {card['colour'].lower()} {card['number']}")
