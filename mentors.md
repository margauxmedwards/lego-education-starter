# For mentors

### What your team needs

- A kit with any of: Single Motor, Double Motor, Color Sensor, Controller.
- The kit's Connection Card, with your devices [set up on it](cards.md).
- A Windows, Mac (Apple chip) or Linux laptop with [git and pixi](quick-start.md#install-the-tools). The Pi's Bluetooth does the work, not the laptop's.
- A Raspberry Pi 4, a 16 GB or larger SD card and a USB webcam.

**Only used the Python `>>>` window before?** [New to this?](first-time.md) explains the rest in plain words, and has a list to send to your school's IT team.

### Things to sort out early

- **Give each team its own Connection Card.** A program that connects to "the first motor it finds" can take over another team's robot. Every script here that connects to the kit uses the cards saved by `pixi run setup`.
- **Update the hardware** before the first session by connecting each device once at [code.legoeducation.com](https://code.legoeducation.com).
- **One program at a time.** Stop one with Ctrl+C before starting the next.
- **Motors start without warning.** Have students hold the robot off the table, or give it clear space, the first time they run anything.
- **Passwords stay out of the code.** Never commit Wi-Fi or Pi passwords to git.

### What has been tried

This guide came from work with one kit and a Raspberry Pi 4 running 64-bit Raspberry Pi OS (Debian 13).

| Laptop | What has been tried |
|---|---|
| Windows 11 | `setup-pi`, and running the programs on the Pi from PowerShell |
| Ubuntu Linux | Logging in to the Pi by hand with `ssh`. `setup-pi` has not been tried. |
| Mac | Nothing yet. The guide has steps for Macs with an Apple chip. |

Before you rely on it:

- Connection Card filtering has been tested on the Raspberry Pi: the saved cards connect, and wrong cards are rejected.
- On the Pi, the camera page and colour sliders have been used, and the dashboard has shown all four devices.
- Steering towards an object has been checked in code. Try it with the wheels off the ground first.
- Running on battery, with several kits nearby, or for the length of a match has not been tried.

### A first session

A suggested order, not yet tried with a class. Do the Pi setup yourself beforehand.

| Stage | Students | Ready to move on when |
|---|---|---|
| 1. Connect | Run `setup` and `connect` | Their own devices say `connected` |
| 2. Move | Run `spin`, then change the number of degrees | They can predict what the motor will do |
| 3. Sense | Watch the [dashboard](dashboard.md), then print a value in a loop | They can say what the numbers mean |
| 4. Combine | Use a reading to control a motor | The robot reacts without anyone typing |
| 5. See | Tune with `camera-setup`, then try `follow-drive` | They can explain why the HSV range matters |

## Before a competition

These examples are for learning. A match robot has to start and run on its own, without a laptop watching it. Plan how your program starts, how the Pi is powered, and what happens when Bluetooth drops. Check what your league allows for Bluetooth and Wi-Fi.
