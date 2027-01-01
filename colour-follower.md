[Home](README.md) · [Mentors](mentors.md) · [Cards](cards.md) · [Laptop](quick-start.md) · [Raspberry Pi](raspberry-pi.md) · [Quick connect](quick-connect.md) · [Colour follower](colour-follower.md) · [Python](python.md) · [Dashboard](dashboard.md) · [Troubleshooting](troubleshooting.md)

# The colour follower

## Meet the frog

<img src="img/frog.jpg" width="250" alt="A small crocheted green frog with black bead eyes and a yellow tummy.">

The robot looks for the frog's green wool. Any object with a strong colour that stands out from the room will work.

## How ours is built

| Front | Side | Top |
|---|---|---|
| <img src="img/robot-front.jpg" width="250" alt="Front view: the webcam faces forwards, above the two drive wheels."> | <img src="img/robot-side.jpg" width="250" alt="Side view: webcam at the front, Raspberry Pi on top, small wheels trailing at the back."> | <img src="img/robot-top.jpg" width="250" alt="Top view: the Raspberry Pi with the webcam plugged into a USB port and its spare cable bundled up."> |

- The **Double Motor** is the base and drives the two large wheels.
- Two small wheels at the back hold it level.
- The **webcam** sits at the front, facing forwards.
- The **Raspberry Pi 4** is on top, held on with a ribbon. A rubber band or hook-and-loop strap would also do.
- The spare webcam cable is bundled so it stays clear of the wheels.

The photos do not show a power supply. To drive untethered, the Pi needs one on board, such as a USB-C power bank rated 5 V, 3 A.

## How the program works

![follow.py takes a picture, keeps the pixels in the HSV range, boxes the biggest patch, chooses wheel speeds and sends them to the motors, then repeats.](img/follow-loop.svg)

![The robot turns towards the object while driving, and stops when the object is close or out of sight.](img/steering.svg)

Things to change at the top of `follow.py`:

| Setting | What it does |
|---|---|
| `FORWARD_SPEED` | Speed towards the object |
| `TURN_SPEED` | How hard it steers |
| `DEAD_ZONE` | How far off centre before it steers |
| `STOP_WIDTH` | How close it gets before stopping |
| `MIN_AREA` | Smallest patch that counts |

## Tuning the colour

Run `pixi run follow` and open <http://localhost:8000> (from a Pi, see [Quick connect](quick-connect.md)). The page shows the camera, a black-and-white view of what matches, and sliders for the minimum and maximum of hue, saturation and value (HSV).

1. Start wide: H 25 to 95, S 30 to 255, V 30 to 255. Your object should turn white.
2. Raise S min until most of the background turns black.
3. Raise V min to remove dark patches.
4. Narrow H until mainly your object is left. Green is roughly 35 to 85.

With `follow-drive` the robot drives towards the object and stops when it fills 40% of the picture width, or when it loses sight of it. Mount the webcam facing forwards. The speeds and stopping distance are at the top of `follow.py`. It will drive at anything in your colour range, so tune first and give it clear floor space.

Each change is saved as you make it. The range goes into `colour.json` on that computer, and the other `follow` commands there use it. It is not copied to your Pi by git, so tune on the Pi (see [Quick connect](quick-connect.md)). Lighting changes the result, so tune again at a new venue.
