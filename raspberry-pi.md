[Home](README.md) · [Mentors](mentors.md) · [Cards](cards.md) · [Laptop](quick-start.md) · [Raspberry Pi](raspberry-pi.md) · [Quick connect](quick-connect.md) · [Colour follower](colour-follower.md) · [Python](python.md) · [Dashboard](dashboard.md) · [Troubleshooting](troubleshooting.md)

# Connect to a Raspberry Pi

You do not need a screen or keyboard for the Pi. You need a Raspberry Pi 4, a 16 GB or larger SD card, a USB webcam and a laptop with an SD card reader.

In the commands below, replace `yourname` and `team1pi` with your own username and hostname.

## 1. Make an SSH key on your laptop

A key lets you log in without typing a password each time. In a terminal (PowerShell on Windows):

```bash
ssh-keygen -t ed25519
```

Press Enter to accept the suggested file. Your public key is the file ending in `.pub`:

```bash
cat ~/.ssh/id_ed25519.pub
```

Never share the other file, the one without `.pub`.

## 2. Write the SD card

**Writing erases the card.** Copy off anything you want first.

In [Raspberry Pi Imager](https://www.raspberrypi.com/software/), choose:

| Setting | Value |
|---|---|
| Device | your Pi model |
| Operating system | **Raspberry Pi OS (64-bit)**. Older or 32-bit systems will not run this project. |
| Storage | your SD card. Check the size matches. |
| Hostname | one per team, such as `team1pi` |
| Username and password | your own, and write the password down somewhere safe |
| Wi-Fi | the network your laptop will use |
| SSH | on, using public-key login. Paste your public key. |

Download Imager from the Raspberry Pi website, because older versions from a package manager may not apply these settings.

## 3. Log in

Put the card in the Pi, power it on and wait a few minutes for the first start. Then:

```bash
ssh yourname@team1pi.local
```

Type `yes` if it asks whether to trust the Pi.

### If you cannot find it

- Check your laptop is on the same Wi-Fi you entered in Imager. A Pi does not join a new network by itself.
- Look for its name in your router's list of devices, and use the IP address in place of `team1pi.local`.
- Some school and venue networks stop devices seeing each other. A phone hotspot or your own router avoids that.
- A network cable to your router can help, as long as SSH is enabled on the card.
- Forgotten the password? Write the card again.

## 4. Install the project

On the Pi:

```bash
curl -fsSL https://pixi.sh/install.sh | sh
source ~/.bashrc
git clone https://github.com/margauxmedwards/lego-education-starter.git
cd lego-education-starter
/usr/sbin/rfkill unblock bluetooth
pixi run setup
pixi run connect
```

Our Pi started with Bluetooth blocked, which the `rfkill` line fixes. Enter your [Connection Card](cards.md) when `setup` asks.

## 5. Get updates later

```bash
cd lego-education-starter
git pull
```

Next: [set up quick connect](quick-connect.md) to see the camera in your browser.
