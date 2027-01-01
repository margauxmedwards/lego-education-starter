[Home](README.md) · [Mentors](mentors.md) · [Cards](cards.md) · [Laptop](quick-start.md) · [Raspberry Pi](raspberry-pi.md) · [Quick connect](quick-connect.md) · [Frog robot](frog-robot.md) · [Python](python.md) · [Troubleshooting](troubleshooting.md)

# The frog robot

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

## Tuning the colour

Run `pixi run frog` and open <http://localhost:8000> (from a Pi, see [Quick connect](quick-connect.md)). The page shows the camera, a black-and-white view of what matches, and sliders for the minimum and maximum of hue, saturation and value (HSV).

1. Start wide: H 25 to 95, S 30 to 255, V 30 to 255. Your object should turn white.
2. Raise S min until most of the background turns black.
3. Raise V min to remove dark patches.
4. Narrow H until mainly your object is left. Green is roughly 35 to 85.

With `frog-drive` the robot drives towards the object and stops when it fills 40% of the picture width, or when it loses sight of it. Mount the webcam facing forwards. The speeds and stopping distance are at the top of `frog.py`. It will drive at anything in your colour range, so tune first and give it clear floor space.

Each change is saved as you make it. The range goes into `frog_colour.json` on that computer, and the other `frog` commands there use it. It is not copied to your Pi by git, so tune on the Pi (see [Quick connect](quick-connect.md)). Lighting changes the result, so tune again at a new venue.
