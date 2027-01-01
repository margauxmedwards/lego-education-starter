"""Step 2: connect to your devices one at a time. Nothing moves."""
import legoeducation as le

import kit

DEVICES = (
    ("Single Motor", le.SingleMotor),
    ("Double Motor", le.DoubleMotor),
    ("Color Sensor", le.ColorSensor),
    ("Controller", le.Controller),
)


def check(name, device_class):
    """Wait for the user, then try to connect. Returns a word for the summary."""
    while True:
        answer = input(f"\n{name}: switch it on and press its pairing button.\n"
                       "Then press Enter here (s = skip, q = quit): ").strip().lower()
        if answer == "q":
            raise KeyboardInterrupt
        if answer == "s":
            return "skipped"
        if answer:
            continue
        print("Looking... (up to 10 seconds for each card)")
        device = kit.connect(device_class)
        if device.connected:
            device.disconnect()
            return "connected"
        print("Not found. Press its pairing button again, then Enter to retry, or s to skip.")


def main():
    kit.load_cards()  # stop now if setup has not been run
    results = {}
    try:
        for name, device_class in DEVICES:
            results[name] = check(name, device_class)
    except (KeyboardInterrupt, EOFError):
        print()
    print("\nSummary")
    for name, _ in DEVICES:
        print(f"  {name}: {results.get(name, 'not checked')}")


if __name__ == "__main__":
    main()
