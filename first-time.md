# New to this? Start here

If you have only ever typed into the Python window, the one with `>>>`, that is enough to start.

There are two computers. You type on **your laptop**. The **Raspberry Pi** rides on the robot and runs the program, and the two talk over Wi-Fi.

## Two windows that look alike

Commands go in the **terminal**. Python code goes after `>>>`. Check the start of the line:

<p data-os="windows">To open the terminal, click Start, type <code>powershell</code> and press Enter.</p>
<p data-os="mac">To open the terminal, press Command+Space, type <code>terminal</code> and press Enter.</p>
<p data-os="linux">To open the terminal, press Ctrl+Alt+T.</p>

| The line starts with | You are in | What to type there |
|---|---|---|
| <span data-os="windows">`PS C:\Users\sam>`</span> | the **terminal** on a Windows laptop | commands, such as `pixi run connect` |
| <span data-os="mac">`sam@MacBook ~ %`</span> | the **terminal** on a Mac | commands, such as `pixi run connect` |
| <span data-os="linux">`sam@laptop:~$`</span> | the **terminal** on a Linux laptop | commands, such as `pixi run connect` |
| `yourname@team1pi:~ $` | the terminal **on the Pi** | commands for the Pi |
| `>>>` | **Python** | Python code, such as `print("hello")` |

- To leave Python, type `exit()` and press Enter.
- To leave the Pi and get back to your laptop, type `exit` and press Enter.
- Type or paste **one line at a time**, then press Enter.
- Wait for the start of the line to come back before you type the next command. Some commands take a few minutes the first time.
- To paste: <span data-os="windows">right-click in PowerShell.</span> <span data-os="mac">press Command+V on a Mac.</span> <span data-os="linux">press Ctrl+Shift+V on Linux.</span>
- Nothing shows while you type a password. It is still working.
- **Ctrl+C stops a running program.** Hold Ctrl and press C. <span data-os="mac">On a Mac this is the Control key, not Command.</span> Use it if the robot is heading for trouble.

## Set up once

Ask whoever looks after your computers to help. Do these in order:

1. [Set up the Raspberry Pi](raspberry-pi.md).
2. [Install the tools and connect your laptop](quick-start.md). It ends with checking your LEGO devices.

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

If you see an error, read its **last line** first. [Troubleshooting](troubleshooting.md) covers the common ones.

Next: [set up your Connection Card](cards.md).
