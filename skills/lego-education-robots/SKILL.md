---
name: lego-education-robots
description: Write, run and debug Python programs that drive a LEGO Education Computer Science & AI kit (Single Motor, Double Motor, Color Sensor, Controller) over Bluetooth from a laptop or Raspberry Pi, with optional webcam vision. Use when building or fixing a robot with the legoeducation Python library.
---

# LEGO Education for robots: developer guide

How to build your own programs for the kit. It works as a Claude skill (copy this
folder to `~/.claude/skills/`) and as plain documentation.

Written against `legoeducation` 1.2.0. LEGO's
[library and API documentation](https://github.com/LEGO/LEGOEducation) is the
authority if this guide and the library disagree. This is a community guide, not
produced or endorsed by the LEGO Group.

## How it fits together

The devices do not run your code. Your computer runs Python, reads sensors over
Bluetooth and sends motor commands back. If the program stops or the connection
drops, nothing on the kit is making decisions.

## Set up

Needs Bluetooth, [pixi](https://pixi.sh) and git.

```bash
git clone https://github.com/margauxmedwards/lego-education-starter.git
cd lego-education-starter
pixi run setup      # save your Connection Card colour and number
pixi run connect    # check each device
cd robot             # keep your programs here, next to kit.py
pixi run python my_program.py
```

In your own project, use Python 3.14 and `legoeducation>=1.2.0,<2` from PyPI, and
copy `robot/kit.py` for card handling (it saves cards one folder up). Add other packages with `pixi add --pypi NAME`.

On a Raspberry Pi use 64-bit Raspberry Pi OS. If Bluetooth is blocked, run
`/usr/sbin/rfkill unblock bluetooth`.

## Connecting

Always filter by Connection Card. A bare `connect()` can take another team's
device in the same room.

```python
import legoeducation as le

import kit                      # from this project

robot = kit.connect(le.DoubleMotor)      # uses the cards saved by setup
if not robot.connected:
    raise SystemExit("Double Motor not found")
```

Without `kit.py`:

```python
robot = le.DoubleMotor()
robot.connect(card_color=le.LEGO_COLOR_ORANGE, card_serial="1234")  # your card
```

- Card colours: green, blue, red, orange, yellow, azure, purple, magenta.
- Keep the card number as a string, so leading zeros survive.
- Failing to find a device does not raise an error. Check `.connected`.
- Each card that does not match can take up to 10 seconds.
- Quit other programs using a device before connecting to it.
- Call `disconnect()` on every device when you finish.

## Commands

Speeds are percentages from -100 to 100. Leaving `speed` out keeps the current
speed. Commands wait until finished unless you pass `blocking=False`; then check
`device.done()`.

### Single Motor (`le.SingleMotor`)

| Call | Does |
|---|---|
| `motor_run_for_degrees(360, speed=50)` | turn by an amount |
| `motor_run_for_time(2000)` | turn for milliseconds |
| `motor_run(speed=30)` | run until stopped |
| `motor_run_to_absolute_position(90)` | go to an angle |
| `motor_run_to_relative_position(0)` | go to a position counted by the motor |
| `motor_reset_relative_position(position=0)` | set that count |
| `motor_set_speed(40)` | set the default speed |
| `motor_stop()` | stop |

Set the direction with `direction=le.MOTOR_MOVE_DIRECTION_CLOCKWISE` or
`..._COUNTERCLOCKWISE`.

### Double Motor (`le.DoubleMotor`)

| Call | Does |
|---|---|
| `movement_move_tank(30, 30)` | drive with left and right speeds until stopped |
| `movement_move_tank_for_degrees(360, speed_left=40, speed_right=20)` | same, for an amount |
| `movement_move_for_degrees(360)` | drive straight by wheel degrees |
| `movement_move_for_time(1000)` | drive for milliseconds |
| `movement_turn_for_degrees(90, direction=le.MOVEMENT_TURN_DIRECTION_RIGHT)` | turn (default is left) |
| `movement_set_speed(40)` | set the default speed |
| `movement_stop()` | stop |
| `imu_reset_yaw_axis(0)` | set the current heading |

Drive backwards with `direction=le.MOVEMENT_MOVE_DIRECTION_BACKWARD`. To command
one side, use the `motor_...` calls with `motor=le.MOTOR_LEFT` or
`le.MOTOR_RIGHT`.

### Any device

```python
device.light_color(le.LEGO_COLOR_GREEN, pattern=le.LIGHT_PATTERN_BREATHE)
device.beep(pattern=le.SOUND_PATTERN_BEEP_DOUBLE, frequency=440)
device.stop_beep()
```

## Readings

Values update in the background while connected. Just after connecting a value
may not have arrived, so allow a moment before relying on it.

| Read | Gives |
|---|---|
| `single.motor.position` | degrees turned |
| `single.motor.absolutePosition` | angle |
| `single.motor.speed` | current speed, % |
| `double.motor[le.MOTOR_LEFT].position` | same fields for each side |
| `double.imu_device.yaw`, `.pitch`, `.roll` | orientation. These look like tenths of a degree; check on your robot |
| `sensor.sensor.color` | compare with `le.LEGO_COLOR_RED` and so on |
| `sensor.sensor.reflection` | reflected light |
| `sensor.sensor.rawRed`, `.rawGreen`, `.rawBlue` | raw colour |
| `sensor.sensor.hue`, `.saturation`, `.value` | HSV |
| `controller.sensor.leftPercent`, `.rightPercent` | lever positions |
| `controller.sensor.leftAngle`, `.rightAngle` | lever angles |
| `device.info_device.batteryLevel` | battery, % |

## Program patterns

### A control loop that always stops the motors

```python
import time

import legoeducation as le

import kit

robot = kit.connect(le.DoubleMotor)
sensor = kit.connect(le.ColorSensor)
try:
    if not (robot.connected and sensor.connected):
        raise SystemExit("Devices not found")
    robot.movement_move_tank(25, 25)
    while robot.connected and sensor.connected:
        if sensor.sensor.color == le.LEGO_COLOR_RED:
            break
        time.sleep(0.05)
finally:
    if robot.connected:
        robot.movement_stop()
        robot.disconnect()
    if sensor.connected:
        sensor.disconnect()
```

If you run over SSH, also stop the motors when the session closes. `drive.py`
shows how to handle `SIGHUP` and `SIGTERM`.

### Sense, decide, act

Keep the decision in a function that takes readings and returns motor speeds.
You can then test it with no hardware, as with `steer()` in `follow.py`:

```python
def steer(box, frame_width):
    """(x, y, w, h) of the target, or None -> (left, right) speeds."""
    if box is None:
        return 0, 0
    x, _, w, _ = box
    if w >= 0.4 * frame_width:
        return 0, 0                      # close enough
    error = (x + w / 2) / (frame_width / 2) - 1     # -1 left .. 1 right
    turn = int(error * 20) if abs(error) > 0.15 else 0
    return 25 + turn, 25 - turn


assert steer(None, 640) == (0, 0)
assert steer((0, 0, 40, 40), 640)[0] < steer((0, 0, 40, 40), 640)[1]
```

### Webcam

`follow.py` finds the biggest patch in an HSV range with OpenCV and serves the
picture as a web page, so a Pi needs no screen. Change the camera number in
`settings.py`. Started on a laptop, every pixi task runs on the Pi over SSH
(`on_pi.py`), so it always uses the Pi's webcam and Bluetooth. Tune the colour again when the lighting changes.

To view a Pi's page from your laptop:

```bash
ssh -L 8765:localhost:8000 yourname@team1pi.local
```

Then open <http://localhost:8765>. Bind web servers to `127.0.0.1` so others on
the network cannot reach them.

### Your own sensors

The library talks only to the four LEGO devices. Connect other sensors to the
computer (USB, GPIO, or an Arduino or micro:bit over `pyserial`) and read them in
the same loop.

## Working safely

- Motors start without warning. Lift the wheels off the ground for a first run.
- Stop motors in `finally`.
- Start at low speeds.
- Do not commit `cards.json`, passwords or Wi-Fi details.

## When it does not work

| Symptom | Try |
|---|---|
| Not found | Switch the device off and on, press its pairing button, check the card colour on its light, run `pixi run setup` |
| `Permission denied (publickey)` | The Pi accepts only SSH keys. Turn on `PasswordAuthentication` there, or add a key |
| A code change does nothing | Tasks run the Pi's copy: push, then `git pull` on the Pi |
| Reading missing or `nan` | Wait a moment after connecting |
| Webcam will not open | Close other programs, change `CAMERA` |
| `Address already in use` | An earlier web program is still running |

## What has been tried

One kit and a Raspberry Pi 4, started from Windows 11 and Ubuntu laptops. Card
filtering, the dashboard and the camera page have been used. Battery running, several kits
in one room and match-length runs have not been tried. Some calls listed above
come from the library's signatures and have not been run on hardware, so try a
new call on its own first.
