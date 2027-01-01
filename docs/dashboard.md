# Step 6: Read your sensors

A web page showing each connected device, its battery level and its live readings.

![The dashboard with four panels: Double Motor, Single Motor, Color Sensor and Controller, each showing battery level and readings.](img/dashboard.png)

| Device | Readings |
|---|---|
| Double Motor | position, angle and speed of each side; yaw, pitch and roll |
| Single Motor | position, angle and speed |
| Color Sensor | colour, reflection, red, green, blue, hue, saturation, value |
| Controller | both levers, as a percentage and an angle |

## Watch them live

Do [step 3](cards.md) first. Then, in the project folder on your laptop:

```bash
pixi run dashboard
```

It runs on the Pi. Open <http://localhost:8000> on your laptop.

Switch devices on at any time; the page finds them by itself, which can take up to a minute. Nothing moves. Turn a motor by hand or move a lever to see the numbers change. Press Ctrl+C to quit.

The yaw, pitch and roll numbers are shown as the motor reports them. They appear to be tenths of a degree, but LEGO's documentation does not say. The Color Sensor shows `none` and zeros when it sees no colour.

The dashboard, `camera-setup` and `follow-drive` use the same port and devices, so run one at a time.

## Read one in your own program

Save this as `my_sensor.py` on the Pi, as in [step 4](move.md#change-the-program), and run it with `pixi run python my_sensor.py`:

```python
import time

import legoeducation as le

import kit

sensor = kit.connect(le.ColorSensor)
if not sensor.connected:
    raise SystemExit("Color Sensor not found")

while sensor.connected:
    if sensor.sensor.color == le.LEGO_COLOR_RED:
        print("I see red")
    else:
        print("Reflection:", sensor.sensor.reflection)
    time.sleep(0.5)
```

Hold something red in front of the sensor. Press Ctrl+C to stop.

Try these:

1. Look for a different colour, such as `le.LEGO_COLOR_BLUE`.
2. Find the reflection number for a white page and a black one. Print `dark` or `light` depending on which side of the middle it is.

Next: [step 7, find a colour with the camera](camera.md).
