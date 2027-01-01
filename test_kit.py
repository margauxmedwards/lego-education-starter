"""Try to connect to each kind of device on your card. Nothing moves."""
import legoeducation as le

import kit

for cls in (le.SingleMotor, le.DoubleMotor, le.ColorSensor, le.Controller):
    device = kit.connect(cls)
    print(f"{cls.__name__}: {'connected' if device.connected else 'not found'}")
    if device.connected:
        device.disconnect()
