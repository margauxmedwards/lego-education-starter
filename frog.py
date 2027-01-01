"""Find a green blob with the webcam.

pixi run frog          camera only
pixi run frog-drive    Double Motor also drives to the blob and stops close to it
Drag the sliders to set the HSV min and max. Press q in the video window to quit.

Add --web to skip the windows and watch at http://localhost:8000 (Ctrl+C to quit).
"""
import json
import signal
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import cv2
import numpy as np

import settings

# HSV range for "frog green" (OpenCV hue runs 0-179). Tune these for your frog and lighting.
LOWER = np.array([35, 80, 50])
UPPER = np.array([85, 255, 255])
MIN_AREA = 500       # ignore blobs smaller than this many pixels
FORWARD_SPEED = 25   # motor speed percent towards the blob; make it negative if the robot backs away
TURN_SPEED = 20      # extra turning speed when the blob is at the edge; negative if it turns away
DEAD_ZONE = 0.15     # don't steer when the blob is this close to the centre
STOP_WIDTH = 0.4     # stop when the blob fills this much of the picture width


SAVED = Path(__file__).with_name("frog_colour.json")
if SAVED.exists():
    LOWER, UPPER = (np.array(v) for v in json.loads(SAVED.read_text()))


BACKEND = cv2.CAP_V4L2 if sys.platform == "linux" else cv2.CAP_ANY

SLIDERS = (("H min", 179), ("S min", 255), ("V min", 255),
           ("H max", 179), ("S max", 255), ("V max", 255))


def make_sliders():
    cv2.namedWindow("HSV range", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("HSV range", 600, 300)
    for (name, top), value in zip(SLIDERS, [*LOWER, *UPPER]):
        cv2.createTrackbar(name, "HSV range", int(value), top, lambda _: None)


def read_sliders():
    global LOWER, UPPER
    values = [cv2.getTrackbarPos(name, "HSV range") for name, _ in SLIDERS]
    LOWER, UPPER = np.array(values[:3]), np.array(values[3:])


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


class Stream(BaseHTTPRequestHandler):
    """Send the newest camera picture to a browser, skipping any it was too slow for."""

    def do_GET(self):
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


def main(drive, web):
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
    if not web:
        make_sliders()
    try:
        if drive:
            import legoeducation as le

            import kit

            motors = kit.connect(le.DoubleMotor)
            if not motors.connected:
                raise SystemExit("Double Motor not found")

        if web:
            # localhost only: reach it from another computer with ssh -L
            server = ThreadingHTTPServer(("127.0.0.1", 8000), Stream)
            server.daemon_threads = True
            threading.Thread(target=server.serve_forever, daemon=True).start()
            print("Watch at http://localhost:8000  (Ctrl+C to quit)", flush=True)

        while True:
            ok, frame = camera.read()
            if not ok:
                break
            if not web:
                read_sliders()
                cv2.imshow("what counts as frog", green_mask(frame))
            box = find_blob(frame)
            if box:
                x, y, w, h = box
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
                cv2.putText(frame, "frog", (x, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            left, right = steer(box, frame.shape[1])
            if motors:
                if left or right:
                    motors.movement_move_tank(speed_left=left, speed_right=right)
                else:
                    motors.movement_stop()
            for row, (label, values) in enumerate((("min", LOWER), ("max", UPPER))):
                text = f"{label}  H {values[0]}  S {values[1]}  V {values[2]}"
                cv2.putText(frame, text, (10, 25 + 25 * row), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            if web:
                latest_jpeg = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 70])[1].tobytes()
            else:
                cv2.imshow("frog finder", frame)
                if cv2.waitKey(30) & 0xFF == ord("q"):
                    break
    except KeyboardInterrupt:
        pass
    finally:
        if not web:
            SAVED.write_text(json.dumps([LOWER.tolist(), UPPER.tolist()]))
        print(f"HSV min {LOWER.tolist()}  max {UPPER.tolist()}", flush=True)
        camera.release()
        if not web:
            cv2.destroyAllWindows()
        if motors and motors.connected:
            motors.movement_stop()
            motors.disconnect()


if __name__ == "__main__":
    main("--drive" in sys.argv, "--web" in sys.argv)
