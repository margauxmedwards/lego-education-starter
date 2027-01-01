# Connect to a Raspberry Pi

You do not need a screen or keyboard for the Pi. You need a Raspberry Pi 4, a 16 GB or larger SD card, a USB webcam and a laptop with an SD card reader.

In the commands below, replace `yourname` and `team1pi` with your own username and hostname.

## 1. Write the SD card

> **Writing erases the card.** Copy off anything you want first.

In [Raspberry Pi Imager](https://www.raspberrypi.com/software/), choose:

| Setting | Value |
|---|---|
| Device | your Pi model |
| Operating system | **Raspberry Pi OS (64-bit)**. Older or 32-bit systems will not run this project. |
| Storage | your SD card. Check the size matches. |
| Hostname | one per team, such as `team1pi` |
| Username and password | your own, and write the password down somewhere safe |
| Wi-Fi | the network your laptop will use |
| SSH | on, using **password** login |

Download Imager from the Raspberry Pi website, because older versions from a package manager may not apply these settings.

## 2. Log in

Put the card in the Pi, power it on and wait a few minutes for the first start. Then, on your laptop, in <span data-os="windows">PowerShell (Windows):</span> <span data-os="mac linux">Terminal (Mac or Linux):</span>

```bash
ssh yourname@team1pi.local
```

Always include `yourname@`. Without it, your laptop sends its own username, which is probably not the one on the Pi.

Type `yes` if it asks whether to trust the Pi, then your Pi's password. Nothing shows while you type it.

Once this works, [install the project on your laptop](quick-start.md) and run `pixi run setup-pi` there. It signs in with your password, then offers to set up an SSH key so you do not need the password again. A key is a pair of files: the public one, ending in `.pub`, goes on the Pi. Never share the other one.

### The Pi refuses your password

`Permission denied (publickey)` means the Pi was set up to accept only SSH keys. Your password is not wrong: the Pi never asks for it. To turn passwords on, log in once with a screen and keyboard plugged into the Pi, or from a computer that already has a key, and run this on the Pi:

```bash
echo 'PasswordAuthentication yes' | sudo tee /etc/ssh/sshd_config.d/00-password.conf
sudo systemctl restart ssh
```

Then run `pixi run setup-pi` on your laptop again. If you cannot log in either way, write the card again and choose password login.

### If you cannot find it

- Check your laptop is on the same Wi-Fi you entered in Imager. A Pi does not join a new network by itself.
- Look for its name in your router's list of devices, and use the IP address in place of `team1pi.local`.
- Some school and venue networks stop devices seeing each other. A phone hotspot or your own router avoids that.
- A network cable to your router can help, as long as SSH is enabled on the card.
- Forgotten the password? Write the card again.

## 3. Install the project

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

## 4. Get updates later

The laptop and the Pi each have their own copy of the project, and programs run from the Pi's copy. So after an update, or after you change a program on your laptop and push it to GitHub, do this **on the Pi**, and on the laptop too:

```bash
cd lego-education-starter
git pull
```

Next: [set up quick connect](quick-connect.md) to see the camera in your browser.
