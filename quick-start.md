# Step 2: Set up your laptop

Everything runs on the Raspberry Pi: it uses the Pi's Bluetooth and the Pi's webcam. Your laptop starts each program over SSH and shows its web page. Finish [step 1](raspberry-pi.md) first, then do this on your laptop.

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

**Mac:** open Terminal and run these one at a time. The first one opens a window; click Install and wait for it to finish:

```bash
xcode-select --install
curl -fsSL https://pixi.sh/install.sh | sh
```

`ssh` is already there.

</div>

<div data-os="linux" markdown="1">

**Linux:** open a terminal and run (this is for Ubuntu and Debian):

```bash
sudo apt install git curl openssh-client
curl -fsSL https://pixi.sh/install.sh | sh
```

</div>

Then **close the terminal and open a new one**, or it will not find the new commands. There are [other ways to install pixi](https://pixi.sh/latest/installation/).

## Connect to your Pi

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
   A key is a pair of files: the public one, ending in `.pub`, goes on the Pi. Never share the other one.

<details markdown="1">
<summary>What is pixi, and why use it?</summary>


[pixi](https://pixi.sh) installs the right version of Python and the libraries for a project into a folder inside that project. The list of what to install is in `pixi.toml`, and the exact versions are recorded in `pixi.lock`.

We used it for three reasons:

- LEGO's instructions ask for Python 3.14. Our Linux laptop had 3.12, and pixi provided 3.14 without changing the system's Python.
- The same project folder works on a Windows laptop, a Linux laptop and the Pi.
- Students type one command, such as `pixi run spin`, and do not need to manage virtual environments.

</details>

<details markdown="1">
<summary>All the commands</summary>


| Command | What it does |
|---|---|
| `pixi run setup-pi` | Saves your Pi login |
| `pixi run setup` | Saves your cards |
| `pixi run cards` | Shows the saved cards |
| `pixi run connect` | Checks the connection |
| `pixi run spin` | Turns the motor once |
| `pixi run drive` | Drives with the two levers |
| `pixi run dashboard` | Shows live readings in a web page |
| `pixi run camera-setup` | Finds a colour with the Pi's webcam |
| `pixi run follow-drive` | Drives to that colour |

</details>

Next: [step 3, connect your kit](cards.md).
