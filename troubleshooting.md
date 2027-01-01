# Troubleshooting

| What you see | Try |
|---|---|
| `not found` | Switch the device off and on, and press its pairing button. Check your cards with `pixi run setup`. Quit other programs using the kit. Update the firmware. |
| `Could not open the webcam` | Check it is plugged in and no other program is using it. Change `CAMERA` in `settings.py`. |
| Black camera picture | Change `CAMERA` in `settings.py`, or check for a privacy shutter. |
| No box around your object | Click the object in the camera picture, adjust the handles, or bring the object closer. |
| `pixi` or `git` is not recognised, or `command not found` | Close the terminal and open a new one. If that does not help, [install the tools](quick-start.md#install-the-tools) again. |
| `pixi run` shows nothing for a while | The first start can be slow on Windows: ours once took over 40 seconds. Wait before pressing Ctrl+C. |
| `Permission denied (publickey)` | The Pi does not accept passwords yet. See [The Pi refuses your password](raspberry-pi.md#the-pi-refuses-your-password). |
| The password is refused | Check the username: run `pixi run setup-pi` and type all of `yourname@team1pi.local`. |
| `No Raspberry Pi saved yet` | Run `pixi run setup-pi` on the laptop. |
| A change you made does nothing | Programs run from the Pi's copy. [Update the project on the Pi](raspberry-pi.md#4-get-updates-later). |
| `team1pi.local` not found | Wait longer, check the laptop is on the same Wi-Fi, or look for the Pi in your router's device list. Some school networks block this. |
| `Address already in use` from `ssh -L` | Another program uses 8765. Pick another number and open that one instead. |
| `OSError: ... Address already in use` from `camera-setup`, `follow-drive` or `dashboard` | An earlier one is still running. Stop it with Ctrl+C, or restart the Pi. |
| `WARN the lock file is up-to-date but uses an older format` | Harmless. Carry on. |
| `channel 3: open failed` | The browser tab is still open after you stopped the program. Close it. |
