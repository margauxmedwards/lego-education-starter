# LEGO Education + Python: a starter guide for teams and mentors

This guide gets a LEGO® Education Computer Science & AI kit running from Python, first on a laptop and then on a Raspberry Pi with a webcam. The computer does the job of the hub: it reads sensors over Bluetooth, runs your program and tells the motors what to do.

It is a community guide. It is not produced or endorsed by the LEGO Group, and it is not a competition rule. Check your league's current rules before building a robot around this.

![The webcam plugs into a Raspberry Pi, which talks to the LEGO devices over Bluetooth. You control the Pi from a laptop over Wi-Fi.](img/system.svg)

**Jump to:** [Mentors](#for-mentors) · [Card setup](#set-up-your-connection-card) · [Quick start](#quick-start) · [Raspberry Pi](#moving-to-a-raspberry-pi) · [Python cheat sheet](#python-cheat-sheet) · [Challenges](#challenges-for-teams) · [Troubleshooting](#troubleshooting)

## For mentors

### What your team needs

- A kit with any of: Single Motor, Double Motor, Color Sensor, Controller.
- The kit's Connection Card, with your devices [set up on it](#set-up-your-connection-card).
- A computer with Bluetooth. Chromebooks will not work, because their Linux environment cannot reach Bluetooth.
- [pixi](https://pixi.sh) and git.
- For the robot stage: a Raspberry Pi 4, a 16 GB or larger SD card and a USB webcam.

### Things to sort out early

- **Give each team its own Connection Card.** A program that connects to "the first motor it finds" can take over another team's robot. Every script here that connects to the kit uses the cards saved by `pixi run setup`.
- **Update the hardware** before the first session by connecting each device once at [code.legoeducation.com](https://code.legoeducation.com).
- **One computer at a time.** Quit the program on the laptop before running it on the Pi.
- **Motors start without warning.** Have students hold the robot off the table, or give it clear space, the first time they run anything.
- **Passwords stay out of the code.** Never commit Wi-Fi or Pi passwords to git.

### What has been tried

This guide came from one afternoon's work with one kit, on an Ubuntu laptop and a Raspberry Pi 4 running 64-bit Raspberry Pi OS (Debian 13). Before you rely on it:

- Connection Card filtering has been tested on the Raspberry Pi: the saved cards connect, and wrong cards are rejected.
- Windows and macOS are included in `pixi.toml` but have not been tried.
- On the Pi, the browser view was tried with the camera only, without motors.
- Running on battery, with several kits nearby, or for the length of a match has not been tried.

### A first session

A suggested order, not yet tried with a class. Do the Pi setup yourself beforehand.

| Stage | Students | Ready to move on when |
|---|---|---|
| 1. Connect | Run `setup` and `connect` | Their own devices say `connected` |
| 2. Move | Run `spin`, then change the number of degrees | They can predict what the motor will do |
| 3. Sense | Print a sensor or lever value in a loop | They can say what the numbers mean |
| 4. Combine | Use a reading to control a motor | The robot reacts without anyone typing |
| 5. See | Tune `frog`, then try `frog-drive` | They can explain why the HSV range matters |

## What is pixi, and why use it?

[pixi](https://pixi.sh) installs the right version of Python and the libraries for a project into a folder inside that project. The list of what to install is in `pixi.toml`, and the exact versions are recorded in `pixi.lock`.

We used it for three reasons:

- LEGO's instructions ask for Python 3.14. Our laptop had 3.12, and pixi provided 3.14 without changing the system's Python.
- The same project folder works on the laptop and the Pi, which have different processors.
- Students type one command, such as `pixi run spin`, and do not need to manage virtual environments.

## Set up your Connection Card

A Connection Card is how your program tells your kit apart from everyone else's. It has a colour and a four-digit number. You tap it on each device once, then give the same colour and number to `pixi run setup`.

![Read the colour and number from your card, tap the card on each switched-on device, and check the device lights up in the card's colour.](img/card-setup.svg)

1. **Read the card.** The number is printed along the bottom, next to a small shape in the card's colour. 1234 in the picture is an example.
2. **Switch a device on** and [tap the card over it](https://education.lego.com/en-us/products/lego-education-connection-cards/45657/). Do this for every motor, sensor and controller you will use.
3. **Check the light.** The device lights up in the card's colour.
4. **Tell the computer.** Run `pixi run setup` and type the colour letter and number. Tapping sets up the device; `setup` tells your program which card to look for. You need both.

With two cards, note which devices you tapped with which. To move a device to another card, tapping it with the new one should do it. If a device shows as `not found`, check its light colour against your card and tap it again.

## Quick start

1. [Install pixi](https://pixi.sh/latest/#installation), then open a new terminal.
2. Get this project:
   ```bash
   git clone https://github.com/margauxmedwards/lego-education-starter.git
   cd lego-education-starter
   ```
3. Set up your kit:
   ```bash
   pixi run setup
   ```
   The first run downloads everything, so it needs internet and takes a while. It asks for the colour and number of your Connection Cards (up to two), and saves them. Type the colour as one letter: `g` green, `b` blue, `r` red, `o` orange, `y` yellow, `a` azure, `p` purple or `m` magenta.
4. Switch your devices on, then check the connection:
   ```bash
   pixi run connect
   ```
   Nothing moves. It asks about one device at a time: press Enter to connect, or `s` to skip.

Your cards are saved in `cards.json` on that computer only. Run `pixi run setup` again to change them, and `pixi run connect` to repeat the check.

## How the setup works

A pixi **task** is a short name for a command. They are listed under `[tasks]` in `pixi.toml`:

```toml
setup = "python setup_kit.py"
connect = "python test_kit.py"
```

So `pixi run setup` runs `setup_kit.py` with the project's own Python and libraries, installing them first if needed. Setting up a kit takes two steps, with a break to switch the devices on.

**Step 1, `pixi run setup`** (`setup_kit.py`) asks for up to two cards, each as a colour letter and a number. It checks that the colour is one it knows and that the number is digits only, then saves them to `cards.json`:

```json
[
  {"colour": "ORANGE", "number": "0049"}
]
```

It does not use Bluetooth, so the devices can be off. The number above is an example.

**Step 2, `pixi run connect`** (`test_kit.py`) goes through the four device types one at a time. Switch a device on and press Enter to connect to it, type `s` to skip one you do not have, or `q` to stop. If it is not found, press Enter to try again. It ends with a summary.

Both this step and the examples that use the kit connect through `kit.connect` in `kit.py`. Each card that does not match costs up to 10 seconds, so a card that works is moved to the front of `cards.json` and tried first next time.

`cards.json` is listed in `.gitignore`, so a team's cards are not committed, and `git pull` does not overwrite them. Each computer needs its own setup: doing it on a laptop does not set up the Pi.

![Run setup, switch on your devices, run connect, tune with frog, then drive with frog-drive.](img/setup-steps.svg)

## The examples

| Command | What it does | Needs |
|---|---|---|
| `pixi run setup` | Saves your cards | Connection Card |
| `pixi run cards` | Shows the saved cards | Nothing |
| `pixi run connect` | Checks the connection | Any device |
| `pixi run spin` | Turns the motor once | Single Motor |
| `pixi run drive` | Drives with the two levers, Ctrl+C to stop | Double Motor, Controller |
| `pixi run frog` | Finds a green object with the webcam | Webcam |
| `pixi run frog-drive` | Also drives to it and stops when close | Webcam, Double Motor |

LEGO's [Python API documentation](https://github.com/LEGO/LEGOEducation) lists everything each device can do.

### Tuning the colour

Run `pixi run frog` and open <http://localhost:8000> (from a Pi, see [See the camera](#3-see-the-camera)). The page shows the camera, a black-and-white view of what matches, and sliders for the minimum and maximum of hue, saturation and value (HSV).

1. Start wide: H 25 to 95, S 30 to 255, V 30 to 255. Your object should turn white.
2. Raise S min until most of the background turns black.
3. Raise V min to remove dark patches.
4. Narrow H until mainly your object is left. Green is roughly 35 to 85.

With `frog-drive` the robot drives towards the object and stops when it fills 40% of the picture width, or when it loses sight of it. Mount the webcam facing forwards. The speeds and stopping distance are at the top of `frog.py`. It will drive at anything in your colour range, so tune first and give it clear floor space.

Each change is saved as you make it. The range goes into `frog_colour.json` on that computer, and the other `frog` commands there use it. It is not copied to your Pi by git, so tune on the Pi (see below). Lighting changes the result, so tune again at a new venue.

## How the frog robot works

![frog.py takes a picture, keeps the pixels in the HSV range, boxes the biggest patch, chooses wheel speeds and sends them to the motors, then repeats.](img/frog-loop.svg)

![The robot turns towards the frog while driving, and stops when the frog is close or out of sight.](img/steering.svg)

Things to change at the top of `frog.py`:

| Setting | What it does |
|---|---|
| `FORWARD_SPEED` | Speed towards the object |
| `TURN_SPEED` | How hard it steers |
| `DEAD_ZONE` | How far off centre before it steers |
| `STOP_WIDTH` | How close it gets before stopping |
| `MIN_AREA` | Smallest patch that counts |

## Moving to a Raspberry Pi

You do not need a screen or keyboard for the Pi.

### 1. Write the SD card

Writing erases the card. In [Raspberry Pi Imager](https://www.raspberrypi.com/software/), choose your Pi model and **Raspberry Pi OS (64-bit)**. An older or 32-bit system will not run this project. In the customisation settings:

- give each Pi its own hostname, such as `team1pi`
- set a username and a password you will remember
- enter the Wi-Fi details
- enable SSH

Put the card in the Pi, power it on and wait a few minutes for the first start.

### 2. Log in and install

From your laptop, with your own username and hostname:

```bash
ssh yourname@team1pi.local
```

Then on the Pi:

```bash
curl -fsSL https://pixi.sh/install.sh | sh
source ~/.bashrc
git clone https://github.com/margauxmedwards/lego-education-starter.git
cd lego-education-starter
/usr/sbin/rfkill unblock bluetooth
pixi run setup
pixi run connect
```

Our Pi started with Bluetooth blocked, which the `rfkill` line fixes.

### 3. See the camera

Plug the webcam into the Pi. Log out, then log in again with a tunnel:

```bash
ssh -L 8765:localhost:8000 yourname@team1pi.local
cd lego-education-starter
pixi run frog
```

Open <http://localhost:8765> on your laptop to see the camera and the sliders. That command does not move anything. To drive, press Ctrl+C and run `pixi run frog-drive`. The page is only reachable through your SSH login.

## Python cheat sheet

A summary of the commands teams are likely to need first, based on LEGO's [Python API documentation](https://github.com/LEGO/LEGOEducation). See there for the full list. Start each program with:

```python
import legoeducation as le

import kit
```

Speeds are percentages from -100 to 100. Check `.connected` before using a device.

### Single Motor

```python
motor = kit.connect(le.SingleMotor)
motor.motor_run_for_degrees(360, speed=50)
motor.motor_run_for_time(2000)        # milliseconds
motor.motor_run(speed=30)             # keeps going...
motor.motor_stop()                    # ...until you stop it
print(motor.motor.position)           # degrees turned
```

### Double Motor

```python
robot = kit.connect(le.DoubleMotor)
robot.movement_move_for_degrees(360)
robot.movement_turn_for_degrees(90, direction=le.MOVEMENT_TURN_DIRECTION_LEFT)
robot.movement_move_tank(speed_left=30, speed_right=30)   # keeps going
robot.movement_stop()
print(robot.imu_device.yaw)           # which way it is facing
```

### Color Sensor and Controller

```python
sensor = kit.connect(le.ColorSensor)
print(sensor.sensor.color == le.LEGO_COLOR_RED)
print(sensor.sensor.reflection)

controller = kit.connect(le.Controller)
print(controller.sensor.leftPercent, controller.sensor.rightPercent)
```

### Lights and sounds (any device)

```python
robot.light_color(le.LEGO_COLOR_GREEN, pattern=le.LIGHT_PATTERN_BREATHE)
robot.beep(pattern=le.SOUND_PATTERN_BEEP_DOUBLE)
```

End every program with `disconnect()` on each device.

## Challenges for teams

Roughly easiest first.

1. **Hello robot:** beep, change the light colour and turn a motor once.
2. **Square dance:** drive in a square with `movement_move_for_degrees` and `movement_turn_for_degrees`. Does it end where it started?
3. **Red light:** drive until the Color Sensor sees red.
4. **Remote control:** change `drive.py` so one lever sets speed and the other steers.
5. **Straight line:** use `imu_device.yaw` to correct the robot when it drifts.
6. **Celebrate:** make `frog.py` beep once when it reaches the frog.
7. **Search party:** make the robot turn slowly until it sees the frog, then drive to it.

Here is a start on challenge 2. It has not been run on a robot.

```python
import legoeducation as le

import kit

robot = kit.connect(le.DoubleMotor)
if not robot.connected:
    raise SystemExit("Double Motor not found")

for side in range(4):
    robot.movement_move_for_degrees(360)
    robot.movement_turn_for_degrees(90, direction=le.MOVEMENT_TURN_DIRECTION_RIGHT)

robot.disconnect()
```

## Adding your own sensors

This library only talks to the four LEGO devices, and you cannot plug other sensors into them. Connect your sensor to the computer instead, as the webcam is here, or through a board such as an Arduino or micro:bit over USB (`pixi add --pypi pyserial`). The program is then a loop: read the sensor, decide, command the motors. `frog.py` is an example.

## Writing your own program

Use `kit.connect` so that you only ever connect to your own cards:

```python
import legoeducation as le

import kit

motor = kit.connect(le.SingleMotor)
if not motor.connected:
    raise SystemExit("Single Motor not found")

motor.motor_run_for_degrees(360)
motor.disconnect()
```

Save your program in the project folder, so `import kit` works, and run it with `pixi run python myprogram.py`.

## Troubleshooting

| What you see | Try |
|---|---|
| `not found` | Switch the device off and on. Check your cards with `pixi run setup`. Quit other programs using the kit. Update the firmware. |
| `Could not open the webcam` | Check it is plugged in and no other program is using it. Change `CAMERA` in `settings.py`. |
| Black camera picture | Change `CAMERA` in `settings.py`, or check for a privacy shutter. |
| No box around your object | Tune the sliders, or bring the object closer. |
| `team1pi.local` not found | Wait longer, check the laptop is on the same Wi-Fi, or look for the Pi in your router's device list. Some school networks block this. |
| `Address already in use` from `ssh -L` | Another program uses 8765. Pick another number and open that one instead. |
| `OSError: ... Address already in use` from `frog` | An earlier `frog` is still running. Stop it with Ctrl+C, or restart the Pi. |
| `channel 3: open failed` | The browser tab is still open after you stopped the program. Close it. |

## Before a competition

These examples are for learning. A match robot has to start and run on its own, without a laptop watching it. Plan how your program starts, how the Pi is powered, and what happens when Bluetooth drops. Check what your league allows for Bluetooth and Wi-Fi.

## Licence

The guide and scripts in this repository are under the [MIT licence](LICENSE). The `legoeducation` library they install is LEGO's and has [its own licence](https://github.com/LEGO/LEGOEducation/blob/HEAD/LICENSE).
