[Home](README.md) · [Mentors](mentors.md) · [Cards](cards.md) · [Laptop](quick-start.md) · [Raspberry Pi](raspberry-pi.md) · [Quick connect](quick-connect.md) · [Colour follower](colour-follower.md) · [Python](python.md) · [Dashboard](dashboard.md) · [Troubleshooting](troubleshooting.md)

# Dashboard

A web page showing each connected device, its battery level and its live readings.

![The dashboard with four panels: Double Motor, Single Motor, Color Sensor and Controller, each showing battery level and readings.](img/dashboard.png)

| Device | Readings |
|---|---|
| Double Motor | position, angle and speed of each side; yaw, pitch and roll |
| Single Motor | position, angle and speed |
| Color Sensor | colour, reflection, red, green, blue, hue, saturation, value |
| Controller | both levers, as a percentage and an angle |

Run [setup](cards.md) first. Then, from your laptop:

```bash
ssh -L 8765:localhost:8000 yourname@team1pi.local
cd lego-education-starter
pixi run dashboard
```

Open <http://localhost:8765>. If you run it on the laptop itself, open <http://localhost:8000>.

Switch devices on at any time; the page finds them by itself, which can take up to a minute. Nothing moves. Turn a motor by hand or move a lever to see the numbers change. Press Ctrl+C to quit.

The yaw, pitch and roll numbers are shown as the motor reports them. They appear to be tenths of a degree, but LEGO's documentation does not say. The Color Sensor shows `nocolor` and zeros when it sees no colour.

The dashboard and `follow` use the same port and devices, so run one at a time.
