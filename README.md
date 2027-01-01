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
| [New to this?](first-time.md) | Start from the Python `>>>` window, with no terminal experience |
| [For mentors](mentors.md) | Plan a session and know what has been tested |
| [Connection Cards](cards.md) | Pair your kit so teams do not clash |
| [Start from your laptop](quick-start.md) | Connect your kit and run the examples on the Pi |
| [Connect to a Raspberry Pi](raspberry-pi.md) | Set up a Pi with no screen |
| [Quick connect](quick-connect.md) | Open the Pi's camera in your browser with one command |
| [Colour follower](colour-follower.md) | Make a robot drive to a green object |
| [Write your own programs](python.md) | Cheat sheet and challenges |
| [Dashboard](dashboard.md) | See live readings from every device |
| [Troubleshooting](troubleshooting.md) | Fix common problems |

For teaching RoboCupJunior more broadly, with any kit, see the [RCJ Teacher Hub](https://rcj.edwardsm.me/).

## Licence

The guide and scripts in this repository are under the [MIT licence](LICENSE). The `legoeducation` library they install is LEGO's and has [its own licence](https://github.com/LEGO/LEGOEducation/blob/HEAD/LICENSE).
