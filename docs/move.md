# Step 4: Move a motor

You need a **Single Motor**, and [step 3](cards.md) done.

## Run it

1. Switch the Single Motor on.
2. In the project folder on your laptop, run:
   ```bash
   pixi run spin
   ```
3. The motor makes one full turn, and the program ends.

## What the program says

The programs are in the `robot` folder. This is all of `spin.py`:

```python
import legoeducation as le

import kit

motor = kit.connect(le.SingleMotor)
if not motor.connected:
    raise SystemExit("Single Motor not found")

motor.motor_run_for_degrees(360)
motor.disconnect()
```

| Line | What it does |
|---|---|
| `import ...` | Brings in LEGO's library, and our `kit.py` which knows your cards |
| `motor = kit.connect(...)` | Finds your motor and gives it the name `motor` |
| `if not motor.connected:` | Stops with a message if there is no motor |
| `motor_run_for_degrees(360)` | Turns 360 degrees, which is one full turn |
| `motor.disconnect()` | Lets go of the motor, ready for the next program |

## Change the program

Make your own copy, on the Pi:

```bash
ssh yourname@team1pi.local
cd lego-education-starter/robot
cp spin.py my_spin.py
nano my_spin.py
```

`nano` is a simple editor. Use the arrow keys, because the mouse does not move the cursor. Find `360` and change it to `720`, press Ctrl+O then Enter to save, and Ctrl+X to leave. Then run your copy:

```bash
pixi run python my_spin.py
```

Working on a copy keeps the original safe, and your file stays put when the project is updated.

## Try these

Change one thing, guess what will happen, then run it.

1. Go faster or slower: `motor.motor_run_for_degrees(720, speed=20)`.
2. Run for two seconds instead of a number of degrees: `motor.motor_run_for_time(2000)`.
3. Turn three times with a loop:
   ```python
   for turn in range(3):
       motor.motor_run_for_degrees(360)
   ```
   Keep the spaces at the start of the second line.

If you see an error, read its **last line** first. [Troubleshooting](troubleshooting.md) covers the common ones.

Next: [step 5, drive the robot](drive.md).
