# New to this? Start here

This page is for teachers and students who have only ever typed into the Python window, the one with `>>>`. That is enough to start. You will copy a few commands, and change one number in a program.

## The idea in one minute

There are two computers:

- **Your laptop** is where you type and watch.
- **The Raspberry Pi** is a small computer that rides on the robot. It runs the program and moves the motors.

Your laptop talks to the Pi over Wi-Fi. If a robot does something, the Pi told it to.

## Two windows that look alike

Most early problems come from typing in the wrong one. Look at the start of the line:

| The line starts with | You are in | What to type there |
|---|---|---|
| <span data-os="windows">`PS C:\Users\sam>`</span> | the **terminal** on a Windows laptop | commands, such as `pixi run connect` |
| <span data-os="mac">`sam@MacBook ~ %`</span> | the **terminal** on a Mac | commands, such as `pixi run connect` |
| <span data-os="linux">`sam@laptop:~$`</span> | the **terminal** on a Linux laptop | commands, such as `pixi run connect` |
| `yourname@team1pi:~ $` | the terminal **on the Pi** | commands for the Pi |
| `>>>` | **Python** | Python code, such as `print("hello")` |

- To leave Python, type `exit()` and press Enter.
- To leave the Pi and get back to your laptop, type `exit` and press Enter.

Unless a page says "on the Pi", type commands in the terminal on your laptop.

## Open the terminal

<div data-os="windows" markdown="1">

**Windows:** click Start, type `powershell` and press Enter.

</div>
<div data-os="mac" markdown="1">

**Mac:** press Command+Space, type `terminal` and press Enter.

</div>
<div data-os="linux" markdown="1">

**Linux:** press Ctrl+Alt+T, or look for Terminal in your apps.

</div>

Some tips:

- Type or paste **one line at a time**, then press Enter.
- Wait for the start of the line to come back before you type the next command. Some commands take a few minutes the first time.
- To paste: <span data-os="windows">right-click in PowerShell.</span> <span data-os="mac">press Command+V on a Mac.</span> <span data-os="linux">press Ctrl+Shift+V on Linux.</span>
- Nothing shows while you type a password. It is still working.
- **Ctrl+C stops a running program.** Hold Ctrl and press C. <span data-os="mac">On a Mac this is the Control key, not Command.</span> Use it if the robot is heading for trouble.

## Set up once

Ask whoever looks after your computers to help with this part. It takes the longest, and you only do it once.

1. [Set up the Raspberry Pi](raspberry-pi.md).
2. [Install the tools and connect your laptop](quick-start.md).

<details markdown="1">
<summary>What to ask your school's IT team</summary>


You can copy this into an email:

> We are running a robotics activity with a LEGO Education kit and a Raspberry Pi. Could you please:
>
> - install Git and [pixi](https://pixi.sh/latest/installation/) on our laptops<span data-os="windows">, on Windows with `winget install Git.Git` and `winget install prefix-dev.pixi`</span>
> - check that `ssh` works in <span data-os="windows">PowerShell</span><span data-os="mac linux"> the terminal</span>
> - allow the laptops to reach github.com, pixi.sh, conda.anaconda.org and pypi.org for the first set-up
> - put the laptops and the Raspberry Pi on a network where devices can connect to each other, using SSH (port 22)

If the school network cannot do the last one, a separate router or a phone hotspot usually can.

</details>

## Every lesson

1. Turn the Pi on and wait a couple of minutes.
2. Open the terminal on your laptop.
3. Go to the project folder. You need to do this each time you open a terminal:
   ```bash
   cd lego-education-starter
   ```
4. Check your LEGO devices. Nothing moves:
   ```bash
   pixi run connect
   ```
5. Clear some space, then turn a motor:
   ```bash
   pixi run spin
   ```

If the motor turned, everything is working.

## Use the Python window you know

You can have the same `>>>` window on the Pi, and move a real motor from it. In the terminal on your laptop, log in to the Pi with your own login:

```bash
ssh yourname@team1pi.local
```

The start of the line changes, because you are now on the Pi. Then:

```bash
cd lego-education-starter
pixi run python
```

Now you have `>>>`. Type these one at a time, with a Single Motor switched on:

```python
import kit
import legoeducation as le
motor = kit.connect(le.SingleMotor)
motor.connected
motor.motor_run_for_degrees(360)
```

`motor.connected` should answer `True`. If it says `False`, press the device's pairing button and type the `motor = ...` line again. Try the last line again with a different number. When you finish:

```python
motor.disconnect()
exit()
```

## Change your first program

A program is the same lines saved in a file, so you do not have to type them again. Stay logged in to the Pi, in the project folder, and make your own copy of `spin.py`:

```bash
cp spin.py my_spin.py
nano my_spin.py
```

`nano` is a simple editor. Use the arrow keys, because the mouse does not move the cursor.

1. Find `360` and change it to `720`. That is two full turns.
2. Press Ctrl+O, then Enter, to save.
3. Press Ctrl+X to leave.
4. Run it:
   ```bash
   pixi run python my_spin.py
   ```

Working on a copy keeps the original safe, and your file stays put when the project is updated.

## When Python shows an error

A block of red or confusing text is normal. **Read the last line first.** It says what went wrong, and the line above it usually shows where. Most often it is a missing bracket or quote, or a capital letter in the wrong place. [Troubleshooting](troubleshooting.md) covers the common messages.

## Words you will meet

| Word | Meaning |
|---|---|
| Terminal | A window where you type commands to a computer |
| Command | One line you type in the terminal |
| Folder | The same folders you see on your desktop. `cd` means "go into this folder". |
| SSH | A safe way to type commands on another computer, here the Pi |
| pixi | Installs the right Python for this project, and runs its programs |
| Git | Downloads the project, and its updates |
| Program or script | A file of Python, ending in `.py` |

Next: [set up your Connection Card](cards.md).
