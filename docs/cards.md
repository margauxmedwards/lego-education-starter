# Step 3: Connect your kit

A Connection Card is how your program tells your kit apart from everyone else's. It has a colour and a four-digit number. You tap it on each device once, then give the same colour and number to `pixi run setup`.

![Read the colour and number from your card, tap the card on each switched-on device, and check the device lights up in the card's colour.](img/card-setup.svg)

1. **Read the card.** The number is printed along the bottom, next to a small shape in the card's colour. 1234 in the picture is an example.
2. **Switch a device on** and [tap the card over it](https://education.lego.com/en-us/products/lego-education-connection-cards/45657/). Do this for every motor, sensor and controller you will use.
3. **Check the light.** The device lights up in the card's colour.
4. **Tell the Pi.** In the project folder on your laptop, run:
   ```bash
   pixi run setup
   ```
   It asks for the colour and number of your cards (up to two), and saves them. Type the colour as one letter: `g` green, `b` blue, `r` red, `o` orange, `y` yellow, `a` azure, `p` purple or `m` magenta.
5. **Check the connection.** Switch your devices on, then run:
   ```bash
   pixi run connect
   ```
   Nothing moves. It asks about one device at a time: press the device's pairing button, then press Enter to connect, or `s` to skip. It ends with a summary, and your devices should say `connected`.

Tapping sets up the device, and `setup` tells your program which card to look for. You need both.

With two cards, note which devices you tapped with which. To move a device to another card, tapping it with the new one should do it. If a device shows as `not found`, check its light colour against your card and tap it again.

<details markdown="1">
<summary>How the setup works</summary>


`setup` saves your cards to `cards.json` on the Pi, for example:

```json
[
  {"colour": "ORANGE", "number": "0049"}
]
```

`connect`, and every example that uses the kit, then connects through `kit.connect` in `kit.py`, which only accepts devices on your cards. Each card that does not match costs up to 10 seconds, so a card that works is tried first next time. `cards.json` is not committed to git, so each Pi needs its own setup.

![Run setup, switch on your devices, run connect, tune with camera-setup, then drive with follow-drive.](img/setup-steps.svg)

</details>

Next: [step 4, move a motor](move.md).
