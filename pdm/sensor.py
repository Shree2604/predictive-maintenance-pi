import time
from gpiozero import DigitalInputDevice


class VibrationSensor:
    def __init__(self, pin):
        self.count = 0
        self.device = DigitalInputDevice(pin)
        self.device.when_activated = self._hit

    def _hit(self):
        self.count += 1

    def read(self):
        """Count vibration pulses for one second."""
        self.count = 0
        time.sleep(1)
        return self.count
