# LEGO Education for robots: using the kits beyond the classroom

Drive a LEGO® Education Computer Science & AI kit with Python and Bluetooth, from a Raspberry Pi with a webcam. Your programs run on the Pi; your Windows, Mac or Linux laptop only starts them and shows their web pages. The Pi does the job of the hub: it reads sensors over Bluetooth, runs your program and tells the motors what to do.

**Read it as a website:** <https://edwardsm.me/lego-education-starter/>

It is a community guide. It is not produced or endorsed by the LEGO Group, and it is not a competition rule. Check your league's current rules before building a robot around this.

![The webcam plugs into a Raspberry Pi, which talks to the LEGO devices over Bluetooth. You control the Pi from a laptop over Wi-Fi.](img/system.svg)

<img src="img/robot-side.jpg" width="420" alt="The robot from the side: webcam at the front over two large wheels, a Raspberry Pi tied on top, and small wheels at the back.">

## Build your own

[skills/lego-education-robots/SKILL.md](skills/lego-education-robots/SKILL.md) is the developer guide: commands, readings and program patterns in one file. Copy its folder to `~/.claude/skills/` to use it as a Claude skill.

## Start here

| Page | Read it to |
|---|---|
| [Step 1: Set up the Raspberry Pi](raspberry-pi.md) | Write the SD card and log in |
| [Step 2: Set up your laptop](quick-start.md) | Install the tools and connect to the Pi |
| [Step 3: Connect your kit](cards.md) | Connection Cards |
| [Step 4: Move a motor](move.md) | Your first program |
| [Step 5: Drive](drive.md) | Controller driving, and a program that drives itself |
| [Step 6: Read your sensors](dashboard.md) | Live dashboard and reading in code |
| [Step 7: Find a colour](camera.md) | Tune the webcam |
| [Step 8: Chase the frog](colour-follower.md) | Put it together |
| [New to this?](first-time.md) | Start from the Python `>>>` window |
| [Quick connect](quick-connect.md) | SSH and the web page |
| [Your own programs](python.md) | Commands and challenges |
| [For mentors](mentors.md) | What you need and a suggested first session |
| [Troubleshooting](troubleshooting.md) | Common problems |

For teaching RoboCupJunior more broadly, with any kit, see the [RCJ Teacher Hub](https://rcj.edwardsm.me/).

## Licence

The guide and scripts in this repository are under the [MIT licence](LICENSE). The `legoeducation` library they install is LEGO's and has [its own licence](https://github.com/LEGO/LEGOEducation/blob/HEAD/LICENSE).
