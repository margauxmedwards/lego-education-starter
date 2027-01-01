# Step 8: Chase the frog

Now the robot drives to the colour you tuned in [step 7](camera.md).

## Meet the frog

<img src="img/frog.jpg" width="250" alt="A small crocheted green frog with black bead eyes and a yellow tummy.">

The robot looks for the frog's green wool. Any object with a strong colour that stands out from the room will work.

## Watch it go

<video class="demo" controls muted loop playsinline preload="metadata" poster="img/chase-poster.jpg" width="478" height="850" aria-label="The real robot turning and driving towards the crocheted frog as it is moved around the carpet"><source src="img/chase.mp4" type="video/mp4"></video>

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

## Run it

1. Do a first run with the wheels off the ground.
2. In the project folder on your laptop, run:
   ```bash
   pixi run follow-drive
   ```
3. Open <http://localhost:8000> to see what the robot sees.
4. Move your object left and right, and watch the wheels.
5. Put the robot on the floor. Press Ctrl+C to stop.

> With `follow-drive` the robot drives towards the object and stops when it fills 40% of the picture width, or when it loses sight of it. Mount the webcam facing forwards. The speeds and stopping distance are at the top of `follow.py`. It will drive at anything in your colour range, so tune first and give it clear floor space.

## How it decides

This is the heart of `steer` in `follow.py`:

```python
error = (x + w / 2 - half) / half  # -1 (left edge) to 1 (right edge)
turn = int(error * TURN_SPEED) if abs(error) > DEAD_ZONE else 0
return FORWARD_SPEED + turn, FORWARD_SPEED - turn
```

`error` says how far the middle of the box is from the middle of the picture. The robot adds that turn to one wheel and takes it from the other, so it curves towards your object.

## Try these

Edit `follow.py` on the Pi with `nano follow.py`. Change one setting, then run `follow-drive` again.

1. Raise `FORWARD_SPEED` from 25 to 35. Does it still find the object?
2. Lower `TURN_SPEED` to 5, then raise it to 40. Which wobbles?
3. Make `STOP_WIDTH` smaller. Does it stop nearer or further away?

To put the file back as it was, run `git checkout follow.py` on the Pi.

Next: [write your own programs](python.md).
