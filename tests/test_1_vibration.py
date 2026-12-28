import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import config
from pdm.sensor import VibrationSensor

sensor = VibrationSensor(config.VIBRATION_PIN)
print("Tap the sensor several times (10 seconds)")
total = 0
for _ in range(10):
    value = sensor.read()
    total += value
    print("vib", value)
print("PASS" if total else "FAIL: check pins 29, 1 and 6")
