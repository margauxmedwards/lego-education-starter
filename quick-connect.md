[Home](README.md) · [Mentors](mentors.md) · [Cards](cards.md) · [Laptop](quick-start.md) · [Raspberry Pi](raspberry-pi.md) · [Quick connect](quick-connect.md) · [Colour follower](colour-follower.md) · [Python](python.md) · [Dashboard](dashboard.md) · [Troubleshooting](troubleshooting.md)

# Quick connect: SSH and a web page

The Pi has no screen, so the program shows its camera as a web page. SSH carries that page to your laptop. [Connect to the Pi](raspberry-pi.md) first.

![Your browser connects to port 8765 on the laptop. SSH carries it, encrypted, to port 8000 on the Pi, where follow.py is listening.](img/tunnel.svg)

## By hand

```bash
ssh -L 8765:localhost:8000 yourname@team1pi.local
cd lego-education-starter
pixi run follow
```

Open <http://localhost:8765>. Press Ctrl+C to stop.

`-L 8765:localhost:8000` means: send whatever reaches port 8765 on my laptop to port 8000 on the Pi.

## Set up a shortcut

Add this to the file `~/.ssh/config` on your laptop (create the file if it is not there):

```text
Host team1pi
    HostName team1pi.local
    User yourname
    LocalForward 8765 localhost:8000
```

Now `ssh team1pi` logs in and opens the tunnel. To log in and start the program in one command:

```bash
ssh -t team1pi 'cd lego-education-starter && ~/.pixi/bin/pixi run follow'
```

Replace `follow` with `follow-drive` to drive. `-t` makes Ctrl+C reach the program. Only one login at a time can use port 8765.

## How the web page is built

`follow.py` runs a small web server using only Python's standard library. It answers three requests:

| Request | What it returns |
|---|---|
| `GET /` | the page with the sliders |
| `GET /stream` | the camera picture, sent as one JPEG after another |
| `POST /set` | nothing; it changes one slider's value |

It listens on `127.0.0.1`, which means only the Pi itself can reach it. Others on the Wi-Fi cannot open it; you get in through your SSH login.

## Build your own

This shows a number on a web page and updates it every second. Replace `read_value` with a sensor reading.

```python
import random
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def read_value():
    return random.randint(0, 100)  # replace with your sensor


class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        body = f'<meta http-equiv="refresh" content="1"><h1>{read_value()}</h1>'.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(body)


print("Open http://localhost:8000  (Ctrl+C to quit)")
ThreadingHTTPServer(("127.0.0.1", 8000), Page).serve_forever()
```

Save it as `my_page.py` in the project folder on the Pi, run `pixi run python my_page.py`, and open <http://localhost:8765> through the same tunnel.
