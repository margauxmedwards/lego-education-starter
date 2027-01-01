# Troubleshooting

| What you see | Try |
|---|---|
| `not found` | Switch the device off and on, and press its pairing button. Check your cards with `pixi run setup`. Quit other programs using the kit. Update the firmware. |
| `Could not open the webcam` | Check it is plugged in and no other program is using it. Change `CAMERA` in `settings.py`. |
| Black camera picture | Change `CAMERA` in `settings.py`, or check for a privacy shutter. |
| No box around your object | Click the object in the camera picture, adjust the handles, or bring the object closer. |
| `team1pi.local` not found | Wait longer, check the laptop is on the same Wi-Fi, or look for the Pi in your router's device list. Some school networks block this. |
| `Address already in use` from `ssh -L` | Another program uses 8765. Pick another number and open that one instead. |
| `OSError: ... Address already in use` from `camera-setup`, `follow-drive` or `dashboard` | An earlier one is still running. Stop it with Ctrl+C, or restart the Pi. |
| `WARN the lock file is up-to-date but uses an older format` | Harmless. Carry on. |
| `channel 3: open failed` | The browser tab is still open after you stopped the program. Close it. |
