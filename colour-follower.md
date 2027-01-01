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

Run `pixi run camera-setup` and open <http://localhost:8000>. It always uses the webcam on the Pi, even when you start it on your laptop (see [Quick connect](quick-connect.md)). The page shows the camera on the left and what matches, in white, on the right. Below are three bars, each with a min and a max handle:

| Bar | What it means |
|---|---|
| Hue (H) | Which colour. Green is roughly 35 to 85. |
| Saturation (S) | Pale to strong |
| Value (V) | Dark to bright |

1. Click your object in the camera picture. This sets all three bars to suit it.
2. If parts of your object are black, move the handles further apart.
3. If the background is white too, raise S min, then V min, then bring the two H handles closer together.
4. Stop when mainly your object is white. **Reset to green** starts again.

This is what a tuned camera can look like. Shaded parts of the frog are still black, but the carpet and wall are black too, and the red box has found the frog. The box covers only the biggest white patch.

![The camera setup page: a crocheted frog in a red box labelled target, the matching pixels in white on the right, and the Hue, Saturation and Value bars underneath.](img/camera-setup.webp)

> With `follow-drive` the robot drives towards the object and stops when it fills 40% of the picture width, or when it loses sight of it. Mount the webcam facing forwards. The speeds and stopping distance are at the top of `follow.py`. It will drive at anything in your colour range, so tune first and give it clear floor space.

Each change is saved as you make it. The range goes into `colour.json` on the Pi, and `follow-drive` uses it. Lighting changes the result, so tune again at a new venue.
