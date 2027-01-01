# Step 5: Drive with the controller

You need a **Double Motor** with wheels, and a **Controller**. See [how ours is built](colour-follower.md#how-ours-is-built).

## Run it

1. Switch both devices on, and give the robot clear floor space.
2. In the project folder on your laptop, run:
   ```bash
   pixi run drive
   ```
3. Wait for `Move the levers to drive.`
4. Push both levers forward to drive. Push one further than the other to turn.
5. Press Ctrl+C to stop.

## What the program says

The part of `drive.py` that drives is a loop:

```python
while motors.connected and controller.connected:
    motors.movement_move_tank(
        speed_left=controller.sensor.leftPercent,
        speed_right=controller.sensor.rightPercent,
    )
    time.sleep(0.1)
```

About ten times a second it reads how far each lever is pushed, from -100 to 100, and uses that as the speed of the wheel on the same side. The rest of the file connects the two devices, and makes sure the motors stop when you quit.

## Try these

Copy the file first, as in [step 4](move.md#change-the-program): `cp drive.py my_drive.py`, then run it with `pixi run python my_drive.py`.

1. **Gentle mode:** halve the speed with `speed_left=int(controller.sensor.leftPercent / 2)`, and the same on the right.
2. **Swapped:** give the left wheel the right lever. What happens when you steer?
3. **One lever:** use `leftPercent` for both wheels. Can you still turn?

## Drive without a controller

A program can drive by itself. This drives forward, turns, and comes back. Save it as `there.py` on the Pi:

```python
import legoeducation as le

import kit

robot = kit.connect(le.DoubleMotor)
if not robot.connected:
    raise SystemExit("Double Motor not found")

robot.movement_move_for_degrees(360)
robot.movement_turn_for_degrees(180, direction=le.MOVEMENT_TURN_DIRECTION_RIGHT)
robot.movement_move_for_degrees(360)
robot.disconnect()
```

Next: [step 6, read your sensors](dashboard.md).
