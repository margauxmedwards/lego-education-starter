# Start from your laptop

Everything runs on the Raspberry Pi: it uses the Pi's Bluetooth and the Pi's webcam. Your laptop starts each program over SSH and shows its web page. [Set up the Pi](raspberry-pi.md) first, then do this on your laptop.

Never used a terminal? Read [New to this?](first-time.md) first.

The `pixi run` commands are the same on Windows, Mac and Linux. Only installing the tools is different.

## Install the tools

<div data-os="windows" markdown="1">

**Windows:** open PowerShell from the Start menu and run:

```powershell
winget install Git.Git
winget install prefix-dev.pixi
```

Windows 10 and 11 normally come with `ssh`. Type `ssh -V` to check.

</div>

<div data-os="mac" markdown="1">

**Mac:** you need a Mac with an Apple chip (M1 or newer). Intel Macs will not work with this project as it is. Open Terminal and run these one at a time. The first one opens a window; click Install and wait for it to finish:

```bash
xcode-select --install
curl -fsSL https://pixi.sh/install.sh | sh
```

`ssh` is already there. We have not tried these steps on a Mac yet, so [tell us](https://github.com/margauxmedwards/lego-education-starter/issues) if something does not work.

</div>

<div data-os="linux" markdown="1">

**Linux:** open a terminal and run (this is for Ubuntu and Debian):

```bash
sudo apt install git curl openssh-client
curl -fsSL https://pixi.sh/install.sh | sh
```

</div>

Then **close the terminal and open a new one**, or it will not find the new commands. There are [other ways to install pixi](https://pixi.sh/latest/installation/).

## Connect everything

1. Open <span data-os="windows">PowerShell.</span> <span data-os="mac linux">Terminal.</span>
2. Get this project:
   ```bash
   git clone https://github.com/margauxmedwards/lego-education-starter.git
   cd lego-education-starter
   ```
3. Connect to your Pi:
   ```bash
   pixi run setup-pi
   ```
   The first run downloads everything, so it needs internet and takes a while. <span data-os="windows">On Windows it can sit for a minute with nothing on the screen.</span> Type your Pi login, such as `yourname@team1pi.local`, then its password. Nothing shows while you type the password. It then asks if you want an SSH key, so you do not need the password next time. Run it again to change Pi.
4. Set up your kit:
   ```bash
   pixi run setup
   ```
   It asks for the colour and number of your Connection Cards (up to two), and saves them. Type the colour as one letter: `g` green, `b` blue, `r` red, `o` orange, `y` yellow, `a` azure, `p` purple or `m` magenta.
5. Switch your devices on, then check the connection:
   ```bash
   pixi run connect
   ```
   Nothing moves. It asks about one device at a time: press the device's pairing button, then press Enter to connect, or `s` to skip.

Your cards are saved in `cards.json` on the Pi. Run `pixi run setup` again to change them, and `pixi run connect` to repeat the check.

<details markdown="1">
<summary>What is pixi, and why use it?</summary>


[pixi](https://pixi.sh) installs the right version of Python and the libraries for a project into a folder inside that project. The list of what to install is in `pixi.toml`, and the exact versions are recorded in `pixi.lock`.

We used it for three reasons:

- LEGO's instructions ask for Python 3.14. Our Linux laptop had 3.12, and pixi provided 3.14 without changing the system's Python.
- The same project folder works on a Windows laptop, a Linux laptop and the Pi.
- Students type one command, such as `pixi run spin`, and do not need to manage virtual environments.

</details>

<details markdown="1">
<summary>How the setup works</summary>


A pixi **task** is a short name for a command. They are listed under `[tasks]` in `pixi.toml`:

```toml
setup = "python on_pi.py setup_kit.py"
connect = "python on_pi.py connect_kit.py"
```

`on_pi.py` runs the program on the Pi: straight away if you are already logged in there, or over SSH from a laptop. So `pixi run setup` runs `setup_kit.py` on the Pi with the project's own Python and libraries, installing them first if needed. Setting up a kit takes two steps, with a break to switch the devices on.

**Step 1, `pixi run setup`** (`setup_kit.py`) asks for up to two cards, each as a colour letter and a number. It checks that the colour is one it knows and that the number is digits only, then saves them to `cards.json`:

```json
[
  {"colour": "ORANGE", "number": "0049"}
]
```

It does not use Bluetooth, so the devices can be off. The number above is an example.

**Step 2, `pixi run connect`** (`connect_kit.py`) goes through the four device types one at a time. Switch a device on, press its pairing button, then press Enter to connect to it, type `s` to skip one you do not have, or `q` to stop. If it is not found, press the pairing button again, then Enter. It ends with a summary.

Both this step and the examples that use the kit connect through `kit.connect` in `kit.py`. Each card that does not match costs up to 10 seconds, so a card that works is moved to the front of `cards.json` and tried first next time.

`cards.json` is listed in `.gitignore`, so a team's cards are not committed, and `git pull` does not overwrite them. Each Pi needs its own setup.

![Run setup, switch on your devices, run connect, tune with camera-setup, then drive with follow-drive.](img/setup-steps.svg)

</details>

## The examples

| Command | What it does | Needs |
|---|---|---|
| `pixi run setup-pi` | Saves your Pi login, and can set up an SSH key | Raspberry Pi |
| `pixi run setup` | Saves your cards | Connection Card |
| `pixi run cards` | Shows the saved cards | Nothing |
| `pixi run connect` | Checks the connection | Any device |
| `pixi run spin` | Turns the motor once | Single Motor |
| `pixi run drive` | Drives with the two levers, Ctrl+C to stop | Double Motor, Controller |
| `pixi run camera-setup` | Finds a green object with the Pi's webcam | Raspberry Pi, webcam |
| `pixi run follow-drive` | Also drives to it and stops when close | Raspberry Pi, webcam, Double Motor |
| `pixi run dashboard` | Shows [live readings](dashboard.md) in a web page | Any device |

LEGO's [Python API documentation](https://github.com/LEGO/LEGOEducation) lists everything each device can do.

To tune the camera colour and drive to an object, see [Colour follower](colour-follower.md).
