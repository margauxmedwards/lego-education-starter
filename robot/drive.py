"""Drive the Double Motor with the Controller levers. Ctrl+C to stop."""
import signal
import time

import legoeducation as le

import kit

def interrupt(*_):
    raise KeyboardInterrupt


# Stop the motors if the SSH session closes, not only on Ctrl+C.
if hasattr(signal, "SIGHUP"):  # not on Windows
    signal.signal(signal.SIGHUP, interrupt)
signal.signal(signal.SIGTERM, interrupt)

motors = controller = None

try:
    motors = kit.connect(le.DoubleMotor)
    controller = kit.connect(le.Controller)
    if not (motors.connected and controller.connected):
        raise SystemExit("Could not find both the Double Motor and the Controller")

    print("Move the levers to drive. Press Ctrl+C to stop.")
    while motors.connected and controller.connected:
        motors.movement_move_tank(
            speed_left=controller.sensor.leftPercent,
            speed_right=controller.sensor.rightPercent,
        )
        time.sleep(0.1)
except KeyboardInterrupt:
    pass
finally:
    # A second Ctrl+C must not interrupt stopping and disconnecting.
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    print("Stopping...")
    if motors and motors.connected:
        motors.movement_stop()
        motors.disconnect()
    if controller and controller.connected:
        controller.disconnect()
