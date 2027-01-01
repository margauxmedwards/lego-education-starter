# Quick connect: SSH and a web page

The Pi has no screen, so the program shows its camera as a web page. SSH carries that page to your laptop. [Set up the Pi](raspberry-pi.md) first.

![Your browser connects to port 8765 on the laptop. SSH carries it, encrypted, to port 8000 on the Pi, where follow.py is listening.](img/tunnel.svg)

## One command

In the project folder on your laptop:

```bash
pixi run setup-pi        # once
pixi run camera-setup
```

`setup-pi` saves your Pi login in `pi.json`. `camera-setup` then starts the program on the Pi, using the Pi's webcam. Open <http://localhost:8000>. Every other `pixi run` command in this project works the same way. To use a different Pi, run `setup-pi` again.

The Pi needs the project [installed](raspberry-pi.md) first. The rest of this page shows how to do the same thing yourself.

## By hand

```bash
ssh -L 8765:localhost:8000 yourname@team1pi.local
cd lego-education-starter
pixi run camera-setup
```

Open <http://localhost:8765>. Press Ctrl+C to stop.

`-L 8765:localhost:8000` means: send whatever reaches port 8765 on my laptop to port 8000 on the Pi.

## Set up a shortcut

Add this to the file `~/.ssh/config` on your laptop (create the file if it is not there). <span data-os="windows">On Windows that is `C:\Users\you\.ssh\config`, and Notepad may add `.txt` to the name, which stops it working.</span>

```text
Host team1pi
    HostName team1pi.local
    User yourname
    LocalForward 8765 localhost:8000
```

Now `ssh team1pi` logs in and opens the tunnel. To log in and start the program in one command, which works the same on Windows, Mac and Linux:

```bash
ssh -t team1pi 'cd lego-education-starter && ~/.pixi/bin/pixi run camera-setup'
```

Replace `camera-setup` with `follow-drive` to drive. `-t` makes Ctrl+C reach the program. Only one login at a time can use port 8765.

<details markdown="1">
<summary>How the web page is built</summary>


`follow.py` runs a small web server using only Python's standard library. It answers these requests:

| Request | What it returns |
|---|---|
| `GET /` | the page with the colour settings |
| `GET /stream` | the camera picture, sent as one JPEG after another |
| `POST /range`, `/pick` or `/reset` | the new colour range, after a handle moves, a click on the picture, or Reset |

It listens on `127.0.0.1`, which means only the Pi itself can reach it. Others on the Wi-Fi cannot open it; you get in through your SSH login.

</details>

<details markdown="1">
<summary>Build your own</summary>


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

Save it as `my_page.py` in the `robot` folder on the Pi, run `pixi run python my_page.py` from that folder, and open <http://localhost:8765> through the same tunnel.

</details>
