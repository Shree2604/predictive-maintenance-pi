"""Watch the motor live and beep when vibration passes the learned limit."""
import collections
import os
import sys

import config
from pdm import model
from pdm.alert import Alarm
from pdm.sensor import VibrationSensor

if not os.path.exists(config.MODEL_FILE):
    sys.exit("No saved limit. Run python train.py first.")

limit = model.load(config.MODEL_FILE)
sensor = VibrationSensor(config.VIBRATION_PIN)
alarm = Alarm(config.BUZZER_PIN)
detector = model.Detector(limit, config.CONFIRM)
window = collections.deque(maxlen=config.WINDOW)
print(f"Limit {limit:.1f}. Monitoring, Ctrl+C to stop.")
try:
    while True:
        window.append(sensor.read())
        if len(window) < config.WINDOW:
            continue
        value = sum(window) / config.WINDOW
        if detector.update(value):
            alarm.beep()
        print(f"{'UNHEALTHY' if detector.sick else 'HEALTHY':10} vib={value:.1f}")
except KeyboardInterrupt:
    print("\nStopped")
