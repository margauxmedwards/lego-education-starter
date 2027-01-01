"""Find a green blob with the webcam, and watch it in a web browser.

pixi run camera-setup    camera and colour settings
pixi run follow-drive    Double Motor also drives to the blob and stops close to it
It always uses the webcam on the Raspberry Pi: started on a laptop, it runs on the Pi over SSH.
Open http://localhost:8000 to watch. Ctrl+C in the terminal quits.
"""
import json
import signal
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import on_pi

# On a laptop, hand over to the Pi now: a Mac does not have the camera library below.
if __name__ == "__main__" and not on_pi.is_pi():
    sys.exit(on_pi.run("follow.py", sys.argv[1:]))

import cv2
import numpy as np

import settings

# Starting HSV range for a green object (OpenCV hue runs 0-179). Tune these for your object and lighting.
LOWER = np.array([35, 80, 50])
UPPER = np.array([85, 255, 255])
MIN_AREA = 500       # ignore blobs smaller than this many pixels
FORWARD_SPEED = 25   # motor speed percent towards the blob; make it negative if the robot backs away
TURN_SPEED = 20      # extra turning speed when the blob is at the edge; negative if it turns away
DEAD_ZONE = 0.15     # don't steer when the blob is this close to the centre
STOP_WIDTH = 0.4     # stop when the blob fills this much of the picture width


START = [*LOWER.tolist(), *UPPER.tolist()]  # what the Reset button goes back to
SAVED = Path(__file__).parent.parent / "colour.json"
if SAVED.exists():
    LOWER, UPPER = (np.array(v) for v in json.loads(SAVED.read_text()))


BACKEND = cv2.CAP_V4L2 if sys.platform == "linux" else cv2.CAP_ANY

TOPS = (179, 255, 255)  # the largest H, S and V


def colour_range():
    """The range as [H min, S min, V min, H max, S max, V max]."""
    return [int(v) for v in (*LOWER, *UPPER)]


def set_range(values):
    """Change the whole HSV range and remember it."""
    global LOWER, UPPER
    low = [max(0, min(int(v), top)) for v, top in zip(values[:3], TOPS)]
    high = [max(a, min(int(v), top)) for v, top, a in zip(values[3:], TOPS, low)]
    LOWER, UPPER = np.array(low), np.array(high)
    SAVED.write_text(json.dumps([low, high]))


def range_around(frame, across, down):
    """Return a range that suits the colour at a point, given as fractions of the picture."""
    height, width = frame.shape[:2]
    x, y = int(across * (width - 1)), int(down * (height - 1))
    patch = frame[max(0, y - 7):y + 8, max(0, x - 7):x + 8]
    h, s, v = np.median(cv2.cvtColor(patch, cv2.COLOR_BGR2HSV).reshape(-1, 3), axis=0)
    return [h - 12, max(40, s - 70), max(40, v - 80), h + 12, 255, 255]


def green_mask(frame):
    """Return (x, y, w, h) of the largest green blob, or None."""
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, LOWER, UPPER)
    return cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))


def find_blob(frame):
    """Return (x, y, w, h) of the largest green blob, or None."""
    mask = green_mask(frame)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None
    largest = max(contours, key=cv2.contourArea)
    if cv2.contourArea(largest) < MIN_AREA:
        return None
    return cv2.boundingRect(largest)


def steer(box, frame_width):
    """Return (left, right) motor speeds to drive towards the blob."""
    if box is None:
        return 0, 0
    x, _, w, _ = box
    if w >= STOP_WIDTH * frame_width:
        return 0, 0  # close enough
    half = frame_width / 2
    error = (x + w / 2 - half) / half  # -1 (left edge) to 1 (right edge)
    turn = int(error * TURN_SPEED) if abs(error) > DEAD_ZONE else 0
    return FORWARD_SPEED + turn, FORWARD_SPEED - turn


latest_jpeg = None
latest_frame = None  # the same picture, before the box is drawn

PAGE = """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Camera setup</title>
<style>
body{font-family:sans-serif;margin:1em auto;padding:0 1em;max-width:70em;background:#f4f5f7;color:#14213d}
h1{margin:0 0 .2em}p{margin:.3em 0 .8em}
#picture{display:block;width:100%;border-radius:8px;cursor:crosshair}
.captions{display:grid;grid-template-columns:1fr 1fr;gap:1em;text-align:center;margin:.4em 0 1em}
section{background:#fff;border-radius:12px;padding:.8em 1em;margin:.7em 0;box-shadow:0 1px 4px #0002}
.top{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.2em 1em}
.numbers{font-weight:bold;font-variant-numeric:tabular-nums}
.bar{position:relative;height:2.2em;margin:.5em 11px 0}
.track{position:absolute;inset:.6em -11px;border-radius:.5em}
.shade{position:absolute;top:.6em;bottom:.6em;background:#f4f5f7d9}
.bar input{position:absolute;left:-11px;width:calc(100% + 22px);height:100%;margin:0;
  appearance:none;-webkit-appearance:none;background:none;pointer-events:none}
.bar input::-webkit-slider-thumb{-webkit-appearance:none;pointer-events:auto;cursor:grab;box-sizing:border-box;
  width:22px;height:32px;border-radius:8px;background:#fff;border:3px solid #14213d}
.bar input::-moz-range-thumb{pointer-events:auto;cursor:grab;box-sizing:border-box;
  width:22px;height:32px;border-radius:8px;background:#fff;border:3px solid #14213d}
.bar input:focus-visible{outline:3px solid #1d5fd0;border-radius:8px}
button{font:inherit;padding:.6em 1em;border-radius:8px;border:2px solid #14213d;background:#fff;cursor:pointer}
</style>
<h1>Camera setup</h1>
<p><b>Click your object in the camera picture.</b> Then drag the handles until only your object is white.</p>
<img id="picture" src="/stream" alt="camera on the left, matching pixels in white on the right">
<div class="captions"><span>Camera: click your object</span><span>What the robot looks for: white</span></div>
<div id="groups"></div>
<button id="reset">Reset to green</button> <span id="status" role="status">Changes are saved as you make them.</span>
<script>
let values = RANGE;  // H min, S min, V min, H max, S max, V max
const GROUPS = [["Hue (H)", "which colour", 179],
                ["Saturation (S)", "pale to strong. Raise the min to ignore grey and white", 255],
                ["Value (V)", "dark to bright. Raise the min to ignore shadows", 255]];
const status = document.getElementById("status");
const bars = GROUPS.map(([name, help, top], i) => {
  const box = document.createElement("section");
  box.innerHTML = `<div class="top"><span><b>${name}</b>: ${help}</span><span class="numbers"></span></div>
    <div class="bar"><div class="track"></div><div class="shade"></div><div class="shade"></div>
    <input type="range" min="0" max="${top}" aria-label="${name} min">
    <input type="range" min="0" max="${top}" aria-label="${name} max"></div>`;
  const [low, high] = box.querySelectorAll("input");
  // A handle pushed past the other one takes it along.
  low.oninput = () => { values[i] = +low.value; values[i + 3] = Math.max(values[i + 3], values[i]); draw(); save(); };
  high.oninput = () => { values[i + 3] = +high.value; values[i] = Math.min(values[i], values[i + 3]); draw(); save(); };
  document.getElementById("groups").append(box);
  return {box, low, high, top};
});
function draw() {
  const hue = values[0] + values[3];  // the middle, doubled because OpenCV's hue stops at 179
  const tracks = ["linear-gradient(to right,red,yellow,lime,cyan,blue,magenta,red)",
                  `linear-gradient(to right,#bbb,hsl(${hue} 100% 45%))`,
                  `linear-gradient(to right,#000,hsl(${hue} 100% 50%))`];
  bars.forEach(({box, low, high, top}, i) => {
    low.value = values[i];
    high.value = values[i + 3];
    low.style.zIndex = values[i] > top / 2 ? 1 : 0;  // keep both handles reachable at the ends
    box.querySelector(".numbers").textContent = `min ${values[i]}   max ${values[i + 3]}`;
    box.querySelector(".track").style.background = tracks[i];
    const [left, right] = box.querySelectorAll(".shade");
    left.style.cssText = `left:-11px;width:calc(${100 * values[i] / top}% + 11px)`;
    right.style.cssText = `right:-11px;width:calc(${100 - 100 * values[i + 3] / top}% + 11px)`;
  });
}
async function post(path) {
  try {
    const reply = await fetch(path, {method: "POST"});
    if (!reply.ok) throw new Error();
    status.textContent = "Saved.";
    return await reply.json();
  } catch (e) {
    status.textContent = "Not saved. Is the program still running?";
  }
}
let saving = false, again = false;
async function save() {  // one at a time, so an older change never lands last
  again = true;
  if (saving) return;
  saving = true;
  while (again) { again = false; await post("/range?v=" + values.join(",")); }
  saving = false;
}
async function replace(path) {
  const reply = await post(path);
  if (reply) { values = reply; draw(); }
}
document.getElementById("picture").onclick = (e) => {
  const area = e.target.getBoundingClientRect();
  const across = (e.clientX - area.left) / area.width * 2;  // the picture is two views side by side
  replace(`/pick?x=${across % 1}&y=${(e.clientY - area.top) / area.height}`);
};
document.getElementById("reset").onclick = () => replace("/reset");
draw();
</script>
"""


class Web(BaseHTTPRequestHandler):
    """The page with the sliders, and the live picture."""

    def do_GET(self):
        if self.path == "/stream":
            self.stream()
        elif self.path == "/":
            page = PAGE.replace("RANGE", json.dumps(colour_range())).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)
        else:
            self.send_error(404)

    def do_POST(self):
        url = urlparse(self.path)
        try:
            query = parse_qs(url.query)
            if url.path == "/range":
                values = [int(v) for v in query["v"][0].split(",")]
                if len(values) != 6:
                    raise ValueError
            elif url.path == "/pick" and latest_frame is not None:
                x, y = float(query["x"][0]), float(query["y"][0])
                if not (0 <= x <= 1 and 0 <= y <= 1):
                    raise ValueError
                values = range_around(latest_frame, x, y)
            elif url.path == "/reset":
                values = START
            else:
                raise ValueError
        except (KeyError, IndexError, ValueError):
            self.send_error(400)
            return
        set_range(values)
        body = json.dumps(colour_range()).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def stream(self):
        """Send the newest picture, skipping any the browser was too slow for."""
        self.send_response(200)
        self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
        self.end_headers()
        sent = None
        try:
            while True:
                jpeg = latest_jpeg
                if jpeg is not sent:
                    self.wfile.write(b"--frame\r\nContent-Type: image/jpeg\r\n\r\n" + jpeg + b"\r\n")
                    sent = jpeg
                time.sleep(0.03)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def log_message(self, *args):
        pass


def interrupt(*_):
    raise KeyboardInterrupt


def main(drive):
    global latest_jpeg, latest_frame
    camera = cv2.VideoCapture(settings.CAMERA, BACKEND)
    if not camera.isOpened():
        raise SystemExit("Could not open the webcam")
    camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # don't queue up old pictures
    # Stop the motors if the SSH session closes.
    if hasattr(signal, "SIGHUP"):  # not on Windows
        signal.signal(signal.SIGHUP, interrupt)
    signal.signal(signal.SIGTERM, interrupt)

    motors = None
    try:
        if drive:
            import legoeducation as le

            import kit

            motors = kit.connect(le.DoubleMotor)
            if not motors.connected:
                raise SystemExit("Double Motor not found")

        # localhost only: reach it from another computer with ssh -L
        server = ThreadingHTTPServer(("127.0.0.1", 8000), Web)
        server.daemon_threads = True
        threading.Thread(target=server.serve_forever, daemon=True).start()
        print("Open http://localhost:8000  (Ctrl+C to quit)", flush=True)

        while True:
            ok, frame = camera.read()
            if not ok:
                break
            latest_frame = frame.copy()
            mask = green_mask(frame)
            box = find_blob(frame)
            if box:
                x, y, w, h = box
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
                cv2.putText(frame, "target", (x, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            if motors:
                left, right = steer(box, frame.shape[1])
                if left or right:
                    motors.movement_move_tank(speed_left=left, speed_right=right)
                else:
                    motors.movement_stop()
            both = np.hstack([frame, cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)])
            latest_jpeg = cv2.imencode(".jpg", both, [cv2.IMWRITE_JPEG_QUALITY, 70])[1].tobytes()
    except KeyboardInterrupt:
        pass
    finally:
        # A second Ctrl+C must not interrupt stopping the motors.
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        camera.release()
        if motors and motors.connected:
            motors.movement_stop()
            motors.disconnect()
        print("  ".join(f"{name} {low} to {high}" for name, low, high in zip("HSV", LOWER, UPPER)), flush=True)


if __name__ == "__main__":
    main("--drive" in sys.argv)
