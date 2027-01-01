"""Find a green blob with the webcam, and watch it in a web browser.

pixi run follow          camera and HSV sliders
pixi run follow-drive    Double Motor also drives to the blob and stops close to it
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


SAVED = Path(__file__).with_name("colour.json")
if SAVED.exists():
    LOWER, UPPER = (np.array(v) for v in json.loads(SAVED.read_text()))


BACKEND = cv2.CAP_V4L2 if sys.platform == "linux" else cv2.CAP_ANY

SLIDERS = (("H min", 179), ("S min", 255), ("V min", 255),
           ("H max", 179), ("S max", 255), ("V max", 255))


def set_slider(index, value):
    """Change one end of the HSV range and remember it."""
    global LOWER, UPPER
    values = [int(v) for v in (*LOWER, *UPPER)]
    values[index] = max(0, min(int(value), SLIDERS[index][1]))
    LOWER, UPPER = np.array(values[:3]), np.array(values[3:])
    SAVED.write_text(json.dumps([values[:3], values[3:]]))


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

PAGE = """<!doctype html>
<meta charset="utf-8"><title>Colour follower</title>
<style>body{font-family:sans-serif;margin:1em}img{max-width:100%}
label{display:flex;gap:1em;align-items:center;max-width:40em;margin:.3em 0}
label span{width:4em}input{flex:1}output{width:3em}</style>
<img src="/stream" alt="camera on the left, matching pixels in white on the right">
<div id="sliders"></div>
<script>
SLIDERS.forEach(([name, top, value], i) => {
  const row = document.createElement("label");
  row.innerHTML = `<span>${name}</span><input type="range" min="0" max="${top}" value="${value}"><output>${value}</output>`;
  row.querySelector("input").oninput = (e) => {
    row.querySelector("output").value = e.target.value;
    fetch(`/set?i=${i}&v=${e.target.value}`, {method: "POST"});
  };
  document.getElementById("sliders").append(row);
});
</script>
"""


class Web(BaseHTTPRequestHandler):
    """The page with the sliders, and the live picture."""

    def do_GET(self):
        if self.path == "/stream":
            self.stream()
        elif self.path == "/":
            values = [int(v) for v in (*LOWER, *UPPER)]
            sliders = [[name, top, value] for (name, top), value in zip(SLIDERS, values)]
            page = PAGE.replace("SLIDERS.forEach", json.dumps(sliders) + ".forEach").encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)
        else:
            self.send_error(404)

    def do_POST(self):
        try:
            query = parse_qs(urlparse(self.path).query)
            set_slider(int(query["i"][0]), int(query["v"][0]))
        except (KeyError, IndexError, ValueError):
            self.send_error(400)
            return
        self.send_response(204)
        self.end_headers()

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
    global latest_jpeg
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
        print(f"HSV min {LOWER.tolist()}  max {UPPER.tolist()}", flush=True)


if __name__ == "__main__":
    main("--drive" in sys.argv)
