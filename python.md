# Write your own programs

> **Developer guide:** [SKILL.md](https://github.com/margauxmedwards/lego-education-starter/blob/main/skills/lego-education-robots/SKILL.md) documents every device, reading and program pattern in one file, for you or an AI coding assistant.

## Python cheat sheet

A summary of the commands teams are likely to need first, based on LEGO's [Python API documentation](https://github.com/LEGO/LEGOEducation). See there for the full list. Start each program with:

```python
import legoeducation as le

import kit
```

Speeds are percentages from -100 to 100. Check `.connected` before using a device.

<details markdown="1">
<summary>Single Motor</summary>


```python
motor = kit.connect(le.SingleMotor)
motor.motor_run_for_degrees(360, speed=50)
motor.motor_run_for_time(2000)        # milliseconds
motor.motor_run(speed=30)             # keeps going...
motor.motor_stop()                    # ...until you stop it
print(motor.motor.position)           # degrees turned
```

</details>

<details markdown="1">
<summary>Double Motor</summary>


```python
robot = kit.connect(le.DoubleMotor)
robot.movement_move_for_degrees(360)
robot.movement_turn_for_degrees(90, direction=le.MOVEMENT_TURN_DIRECTION_LEFT)
robot.movement_move_tank(speed_left=30, speed_right=30)   # keeps going
robot.movement_stop()
print(robot.imu_device.yaw)           # which way it is facing
```

</details>

<details markdown="1">
<summary>Color Sensor and Controller</summary>


```python
sensor = kit.connect(le.ColorSensor)
print(sensor.sensor.color == le.LEGO_COLOR_RED)
print(sensor.sensor.reflection)

controller = kit.connect(le.Controller)
print(controller.sensor.leftPercent, controller.sensor.rightPercent)
```

</details>

<details markdown="1">
<summary>Lights and sounds (any device)</summary>


```python
robot.light_color(le.LEGO_COLOR_GREEN, pattern=le.LIGHT_PATTERN_BREATHE)
robot.beep(pattern=le.SOUND_PATTERN_BEEP_DOUBLE)
```

End every program with `disconnect()` on each device.

</details>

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

Programs run on the Pi, so write yours there: log in with `ssh yourname@team1pi.local`, go to the project folder with `cd lego-education-starter`, and edit it with `nano myprogram.py`. Keep it in that folder, so `import kit` works, and run it with `pixi run python myprogram.py`. [New to this?](first-time.md#change-your-first-program) shows each step.

## Adding your own sensors

This library only talks to the four LEGO devices, and you cannot plug other sensors into them. Connect your sensor to the computer instead, as the webcam is here, or through a board such as an Arduino or micro:bit over USB (`pixi add --pypi pyserial`). The program is then a loop: read the sensor, decide, command the motors. `follow.py` is an example.

## Challenges for teams

Roughly easiest first.

1. **Hello robot:** beep, change the light colour and turn a motor once.
2. **Square dance:** drive in a square with `movement_move_for_degrees` and `movement_turn_for_degrees`. Does it end where it started?
3. **Red light:** drive until the Color Sensor sees red.
4. **Remote control:** change `drive.py` so one lever sets speed and the other steers.
5. **Straight line:** use `imu_device.yaw` to correct the robot when it drifts.
6. **Celebrate:** make `follow.py` beep once when it reaches the object.
7. **Search party:** make the robot turn slowly until it sees its target, then drive to it.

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
