# Step 7: Find a colour with the camera

You need a **USB webcam** plugged into the Pi, and something with a strong colour. Nothing moves in this step.

## Tune the colour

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

Each change is saved as you make it. The range goes into `colour.json` on the Pi, and `follow-drive` uses it. Lighting changes the result, so tune again at a new venue.

## How it finds your object

```python
hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, LOWER, UPPER)
```

The first line describes every pixel by its hue, saturation and value. The second turns a pixel white if all three are between your minimum and maximum, and black if not. The program then draws a box around the biggest white patch.

## Try these

1. Tune for a different object, such as a red block or a blue cup.
2. Move your object further away. When does the box disappear? The smallest patch that counts is `MIN_AREA` in `follow.py`.
3. Turn the room lights down. Which bar do you need to change?

Next: [step 8, chase it](colour-follower.md).
