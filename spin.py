"""Turn the Single Motor once."""
import legoeducation as le

import kit

motor = kit.connect(le.SingleMotor)
if not motor.connected:
    raise SystemExit("Single Motor not found")

motor.motor_run_for_degrees(360)
motor.disconnect()
