"""Show every connected device and its live readings in a web browser.

pixi run dashboard     then open http://localhost:8000. Ctrl+C quits.
Nothing moves. Devices can be switched on after it starts.
"""
import json
import signal
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import legoeducation as le

import kit

DEVICES = (
    ("Double Motor", le.DoubleMotor),
    ("Single Motor", le.SingleMotor),
    ("Color Sensor", le.ColorSensor),
    ("Controller", le.Controller),
)
COLOUR_NAMES = {
    value: name.removeprefix("LEGO_COLOR_").lower().replace("nocolor", "none")
    for name, value in vars(le).items()
    if name.startswith("LEGO_COLOR_") and isinstance(value, int)
}
connected = {}  # device name -> device


def motor_readings(motor, prefix=""):
    return [
        [f"{prefix}position", f"{motor.position}°"],
        [f"{prefix}angle", f"{motor.absolutePosition}°"],
        [f"{prefix}speed", f"{motor.speed}%"],
    ]


def readings(name, device):
    """The values to show for one device, as [label, text] pairs."""
    if name == "Double Motor":
        imu = device.imu_device
        return (motor_readings(device.motor[le.MOTOR_LEFT], "left ")
                + motor_readings(device.motor[le.MOTOR_RIGHT], "right ")
                + [["yaw", imu.yaw], ["pitch", imu.pitch], ["roll", imu.roll]])
    if name == "Single Motor":
        return motor_readings(device.motor)
    if name == "Color Sensor":
        s = device.sensor
        return [["colour", COLOUR_NAMES.get(s.color, s.color)], ["reflection", s.reflection],
                ["red", s.rawRed], ["green", s.rawGreen], ["blue", s.rawBlue],
                ["hue", s.hue], ["saturation", s.saturation], ["value", s.value]]
    s = device.sensor
    return [["left lever", f"{s.leftPercent}%"], ["right lever", f"{s.rightPercent}%"],
            ["left angle", f"{s.leftAngle}°"], ["right angle", f"{s.rightAngle}°"]]


def snapshot():
    result = []
    for name, _ in DEVICES:
        device = connected.get(name)
        entry = {"name": name, "connected": bool(device and device.connected)}
        if entry["connected"]:
            try:
                entry["battery"] = device.info_device.batteryLevel
                entry["readings"] = readings(name, device)
            except (AttributeError, IndexError, TypeError):
                entry["readings"] = []  # no reading has arrived yet
        result.append(entry)
    return result


def keep_connecting(stop):
    """Look for any device that is missing, then wait a moment and look again."""
    while not stop.is_set():
        for name, device_class in DEVICES:
            if stop.is_set():
                return
            if name in connected and connected[name].connected:
                continue
            device = kit.connect(device_class)
            if device.connected:
                connected[name] = device
        stop.wait(2)


PAGE = """<!doctype html>
<meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Kit dashboard</title>
<style>
body{font-family:sans-serif;margin:1.5em;background:#f4f5f7;color:#14213d}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(15em,1fr));gap:1em}
section{background:#fff;border-radius:12px;padding:1em;box-shadow:0 1px 4px #0002}
section.off{opacity:.5}h2{margin:0}p{margin:.2em 0 .8em;color:#555}
dl{display:grid;grid-template-columns:1fr auto;gap:.3em 1em;margin:0}
dd{margin:0;font-weight:bold;font-variant-numeric:tabular-nums;color:#1d5fd0}
</style>
<h1>Kit dashboard</h1><main></main>
<script>
const make = (tag, text) => { const e = document.createElement(tag); e.textContent = text; return e; };
async function update() {
  try {
    const devices = await (await fetch("/data")).json();
    document.querySelector("main").replaceChildren(...devices.map(d => {
      const card = make("section", ""), list = make("dl", "");
      card.className = d.connected ? "" : "off";
      for (const [label, value] of d.readings || []) list.append(make("dt", label), make("dd", value));
      card.append(make("h2", d.name),
                  make("p", d.connected ? `battery ${d.battery ?? "?"}%` : "looking for it..."), list);
      return card;
    }));
  } catch (e) {
    document.querySelector("main").replaceChildren(
      make("p", "The dashboard has stopped. Start it again, then reload this page."));
    return;  // stop asking, so SSH does not keep printing errors
  }
  setTimeout(update, 250);
}
update();
</script>
"""


class Web(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            body, kind = PAGE.encode(), "text/html; charset=utf-8"
        elif self.path == "/data":
            body, kind = json.dumps(snapshot()).encode(), "application/json"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def interrupt(*_):
    raise KeyboardInterrupt


def main():
    kit.load_cards()  # stop now if setup has not been run
    if hasattr(signal, "SIGHUP"):  # not on Windows
        signal.signal(signal.SIGHUP, interrupt)
    signal.signal(signal.SIGTERM, interrupt)

    # localhost only: reach it from another computer with ssh -L
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Web)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    print("Open http://localhost:8000  (Ctrl+C to quit)", flush=True)

    stop = threading.Event()
    finder = threading.Thread(target=keep_connecting, args=(stop,), daemon=True)
    finder.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        print("Disconnecting...", flush=True)
        stop.set()
        finder.join(timeout=25)
        for device in connected.values():
            if device.connected:
                device.disconnect()


if __name__ == "__main__":
    main()
