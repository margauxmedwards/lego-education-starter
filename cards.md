[Home](README.md) · [Mentors](mentors.md) · [Cards](cards.md) · [Laptop](quick-start.md) · [Raspberry Pi](raspberry-pi.md) · [Quick connect](quick-connect.md) · [Colour follower](colour-follower.md) · [Python](python.md) · [Dashboard](dashboard.md) · [Troubleshooting](troubleshooting.md)

# Set up your Connection Card

A Connection Card is how your program tells your kit apart from everyone else's. It has a colour and a four-digit number. You tap it on each device once, then give the same colour and number to `pixi run setup`.

![Read the colour and number from your card, tap the card on each switched-on device, and check the device lights up in the card's colour.](img/card-setup.svg)

1. **Read the card.** The number is printed along the bottom, next to a small shape in the card's colour. 1234 in the picture is an example.
2. **Switch a device on** and [tap the card over it](https://education.lego.com/en-us/products/lego-education-connection-cards/45657/). Do this for every motor, sensor and controller you will use.
3. **Check the light.** The device lights up in the card's colour.
4. **Tell the computer.** Run `pixi run setup` and type the colour letter and number. Tapping sets up the device; `setup` tells your program which card to look for. You need both.

With two cards, note which devices you tapped with which. To move a device to another card, tapping it with the new one should do it. If a device shows as `not found`, check its light colour against your card and tap it again.
