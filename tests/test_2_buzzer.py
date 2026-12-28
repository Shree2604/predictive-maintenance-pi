import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import time

import config
from pdm.alert import Alarm

alarm = Alarm(config.BUZZER_PIN)
alarm.beep()
time.sleep(2)
print("Heard 3 beeps? PASS. If not, check pins 15 and 14.")
