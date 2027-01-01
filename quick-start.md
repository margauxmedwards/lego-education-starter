[Home](README.md) · [Mentors](mentors.md) · [Cards](cards.md) · [Laptop](quick-start.md) · [Raspberry Pi](raspberry-pi.md) · [Quick connect](quick-connect.md) · [Colour follower](colour-follower.md) · [Python](python.md) · [Dashboard](dashboard.md) · [Troubleshooting](troubleshooting.md)

# Start on a laptop

1. [Install pixi](https://pixi.sh/latest/#installation), then open a new terminal.
2. Get this project:
   ```bash
   git clone https://github.com/margauxmedwards/lego-education-starter.git
   cd lego-education-starter
   ```
3. Set up your kit:
   ```bash
   pixi run setup
   ```
   The first run downloads everything, so it needs internet and takes a while. It asks for the colour and number of your Connection Cards (up to two), and saves them. Type the colour as one letter: `g` green, `b` blue, `r` red, `o` orange, `y` yellow, `a` azure, `p` purple or `m` magenta.
4. Switch your devices on, then check the connection:
   ```bash
   pixi run connect
   ```
   Nothing moves. It asks about one device at a time: press Enter to connect, or `s` to skip.

Your cards are saved in `cards.json` on that computer only. Run `pixi run setup` again to change them, and `pixi run connect` to repeat the check.

## What is pixi, and why use it?

[pixi](https://pixi.sh) installs the right version of Python and the libraries for a project into a folder inside that project. The list of what to install is in `pixi.toml`, and the exact versions are recorded in `pixi.lock`.

We used it for three reasons:

- LEGO's instructions ask for Python 3.14. Our laptop had 3.12, and pixi provided 3.14 without changing the system's Python.
- The same project folder works on the laptop and the Pi, which have different processors.
- Students type one command, such as `pixi run spin`, and do not need to manage virtual environments.

## How the setup works

A pixi **task** is a short name for a command. They are listed under `[tasks]` in `pixi.toml`:

```toml
setup = "python setup_kit.py"
connect = "python connect_kit.py"
```

So `pixi run setup` runs `setup_kit.py` with the project's own Python and libraries, installing them first if needed. Setting up a kit takes two steps, with a break to switch the devices on.

**Step 1, `pixi run setup`** (`setup_kit.py`) asks for up to two cards, each as a colour letter and a number. It checks that the colour is one it knows and that the number is digits only, then saves them to `cards.json`:

```json
[
  {"colour": "ORANGE", "number": "0049"}
]
```

It does not use Bluetooth, so the devices can be off. The number above is an example.

**Step 2, `pixi run connect`** (`connect_kit.py`) goes through the four device types one at a time. Switch a device on and press Enter to connect to it, type `s` to skip one you do not have, or `q` to stop. If it is not found, press Enter to try again. It ends with a summary.

Both this step and the examples that use the kit connect through `kit.connect` in `kit.py`. Each card that does not match costs up to 10 seconds, so a card that works is moved to the front of `cards.json` and tried first next time.

`cards.json` is listed in `.gitignore`, so a team's cards are not committed, and `git pull` does not overwrite them. Each computer needs its own setup: doing it on a laptop does not set up the Pi.

![Run setup, switch on your devices, run connect, tune with follow, then drive with follow-drive.](img/setup-steps.svg)

## The examples

| Command | What it does | Needs |
|---|---|---|
| `pixi run setup` | Saves your cards | Connection Card |
| `pixi run cards` | Shows the saved cards | Nothing |
| `pixi run connect` | Checks the connection | Any device |
| `pixi run spin` | Turns the motor once | Single Motor |
| `pixi run drive` | Drives with the two levers, Ctrl+C to stop | Double Motor, Controller |
| `pixi run follow` | Finds a green object with the webcam | Webcam |
| `pixi run follow-drive` | Also drives to it and stops when close | Webcam, Double Motor |
| `pixi run dashboard` | Shows [live readings](dashboard.md) in a web page | Any device |

LEGO's [Python API documentation](https://github.com/LEGO/LEGOEducation) lists everything each device can do.

To tune the camera colour and drive to an object, see [Colour follower](colour-follower.md).
