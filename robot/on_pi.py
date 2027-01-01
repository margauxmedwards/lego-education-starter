"""Run this project's programs on the Raspberry Pi, even when they are started on a laptop.

python on_pi.py spin.py    on the Pi: runs spin.py. On a laptop: runs it on the Pi over SSH.
"""
import json
import re
import runpy
import shlex
import subprocess
import sys
from pathlib import Path

PI_FILE = Path(__file__).parent.parent / "pi.json"  # this computer only, not in git
WEB_PAGES = ("follow.py", "dashboard.py")  # these show a page on port 8000


def is_pi():
    try:
        return "Raspberry Pi" in Path("/proc/device-tree/model").read_text()
    except OSError:
        return False


def pi_address():
    """Return the login saved by `pixi run setup-pi`."""
    if not PI_FILE.exists():
        raise SystemExit("No Raspberry Pi saved yet. Run: pixi run setup-pi")
    return json.loads(PI_FILE.read_text())["address"]


def try_key(address):
    """Sign in without a password. Returns (worked, ssh's error message)."""
    result = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", address, "true"],
                            capture_output=True, text=True, stdin=subprocess.DEVNULL)
    return result.returncode == 0, result.stderr


def public_key():
    """Return this computer's public key, making a key pair if there is none."""
    folder = Path.home() / ".ssh"
    for name in ("id_ed25519", "id_ecdsa", "id_rsa"):
        if (folder / name).exists() and (folder / f"{name}.pub").exists():
            return (folder / f"{name}.pub").read_text().strip()
    new = folder / "id_ed25519"
    if new.exists():
        raise SystemExit(f"{new} has no matching .pub file, so no key was set up.")
    folder.mkdir(mode=0o700, exist_ok=True)
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(new)], check=True)
    return new.with_suffix(".pub").read_text().strip()


def add_key(address):
    """Put this computer's public key on the Pi, keeping any keys already there."""
    key = shlex.quote(public_key())
    keys = "~/.ssh/authorized_keys"
    print("Enter the Pi's password one more time to save the key there.", flush=True)
    subprocess.run(["ssh", address, f"umask 077; mkdir -p ~/.ssh && touch {keys} && "
                    f"(grep -qxF {key} {keys} || printf '\\n%s\\n' {key} >> {keys})"])
    if try_key(address)[0]:
        print("Done. You will not need the password next time.")
    else:
        print("The key did not work, so the Pi will keep asking for the password.")


def explain_failure(address):
    if "Permission denied (publickey)" in try_key(address)[1]:
        print("This Pi does not accept passwords, only SSH keys, and it does not have this computer's key.\n"
              "See 'The Pi refuses your password' in raspberry-pi.md.")
    else:
        print("Could not sign in to the Pi, or the connection was lost. Check it is on and on the same network.\n"
              "Wrong login? Run: pixi run setup-pi")


def setup_pi():
    """Ask for the Pi's login, sign in with the password, then offer an SSH key."""
    if is_pi():
        raise SystemExit("This is the Pi already. Run setup-pi on your laptop.")
    saved = pi_address() if PI_FILE.exists() else ""
    hint = f" (Enter keeps {saved})" if saved else ", such as yourname@team1pi.local"
    address = input(f"Your Pi's login{hint}: ").strip() or saved
    # The username is needed, or ssh uses the laptop's. A leading "-" would be read as an option.
    if not re.fullmatch(r"\w[\w.-]*@\w[\w.-]*", address):
        raise SystemExit("Type the username, then @, then the Pi's name. Nothing was changed.")
    print("Signing in. If it asks for the Pi's password, nothing shows while you type.", flush=True)
    if subprocess.run(["ssh", "-o", "ConnectTimeout=10", address, "true"]).returncode:
        explain_failure(address)
        raise SystemExit("Nothing was changed.")
    PI_FILE.write_text(json.dumps({"address": address}) + "\n")
    print(f"Signed in. Saved to {PI_FILE.name}.")
    if try_key(address)[0]:
        print("Your SSH key works, so no password is needed.")
    elif input("\nSet up an SSH key, so you do not need the password next time? (y/n): ").strip().lower() in ("y", "yes"):
        add_key(address)
    else:
        print("OK, keep using the password. Run setup-pi again if you change your mind.")
    print("Next: pixi run setup")


def ssh_command(address, script, args=()):
    """Log in and start the script there. Web pages are carried back to this computer."""
    command = ["ssh", "-t", "-o", "ConnectTimeout=10"]
    if script in WEB_PAGES:
        command += ["-o", "ExitOnForwardFailure=yes", "-L", "8000:localhost:8000"]
    program = " ".join(["python", f"robot/{script}", *args])
    return command + [address, f"cd lego-education-starter && ~/.pixi/bin/pixi run {program}"]


def run(script, args=()):
    """Run the script on the Pi and return its exit code."""
    address = pi_address()
    print(f"Running on the Pi ({address})...", flush=True)
    try:
        code = subprocess.run(ssh_command(address, script, args)).returncode
    except FileNotFoundError:
        raise SystemExit("The ssh program is not installed on this computer.")
    except KeyboardInterrupt:
        return 130
    if code == 255:  # ssh's own errors
        explain_failure(address)
    return code


if __name__ == "__main__":
    name = sys.argv[1]
    if name == "setup-pi":
        try:
            setup_pi()
        except (KeyboardInterrupt, EOFError):
            raise SystemExit("\nSetup stopped.")
    elif is_pi():
        runpy.run_path(str(Path(__file__).with_name(name)), run_name="__main__")
    else:
        sys.exit(run(name))
