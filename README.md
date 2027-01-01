# LEGO Education for robots: using the kits beyond the classroom

Drive a LEGO® Education Computer Science & AI kit with Python and Bluetooth, from a Raspberry Pi with a webcam. Your programs run on the Pi; your Windows, Mac or Linux laptop only starts them and shows their web pages. The Pi does the job of the hub: it reads sensors over Bluetooth, runs your program and tells the motors what to do.

**Read it as a website:** <https://edwardsm.me/lego-education-starter/>

<img src="docs/img/chase.gif" width="240" alt="The robot turning and driving towards the crocheted frog as it is moved around the carpet.">

It is a community guide. It is not produced or endorsed by the LEGO Group, and it is not a competition rule. Check your league's current rules before building a robot around this.

![The webcam plugs into a Raspberry Pi, which talks to the LEGO devices over Bluetooth. You control the Pi from a laptop over Wi-Fi.](docs/img/system.svg)

<img src="docs/img/robot-side.jpg" width="420" alt="The robot from the side: webcam at the front over two large wheels, a Raspberry Pi tied on top, and small wheels at the back.">

## Build your own

[skills/lego-education-robots/SKILL.md](skills/lego-education-robots/SKILL.md) is the developer guide: commands, readings and program patterns in one file. Copy its folder to `~/.claude/skills/` to use it as a Claude skill.

## What is where

| Folder | What is in it |
|---|---|
| `robot/` | The Python programs that run the kit |
| `docs/` | The website: one page for each step, plus pictures |
| `skills/` | The developer guide |

## Start here

| Page | Read it to |
|---|---|
| [Step 1: Set up the Raspberry Pi](docs/raspberry-pi.md) | Write the SD card and log in |
| [Step 2: Set up your laptop](docs/quick-start.md) | Install the tools and connect to the Pi |
| [Step 3: Connect your kit](docs/cards.md) | Connection Cards |
| [Step 4: Move a motor](docs/move.md) | Your first program |
| [Step 5: Drive](docs/drive.md) | Controller driving, and a program that drives itself |
| [Step 6: Read your sensors](docs/dashboard.md) | Live dashboard and reading in code |
| [Step 7: Find a colour](docs/camera.md) | Tune the webcam |
| [Step 8: Chase the frog](docs/colour-follower.md) | Put it together |
| [New to this?](docs/first-time.md) | Start from the Python `>>>` window |
| [Quick connect](docs/quick-connect.md) | SSH and the web page |
| [Your own programs](docs/python.md) | Commands and challenges |
| [For mentors](docs/mentors.md) | What you need and a suggested first session |
| [Troubleshooting](docs/troubleshooting.md) | Common problems |

For teaching RoboCupJunior more broadly, with any kit, see the [RCJ Teacher Hub](https://rcj.edwardsm.me/).

## Licence

The guide and scripts in this repository are under the [MIT licence](LICENSE). The `legoeducation` library they install is LEGO's and has [its own licence](https://github.com/LEGO/LEGOEducation/blob/HEAD/LICENSE).
