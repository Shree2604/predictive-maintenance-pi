from gpiozero import Buzzer


class Alarm:
    def __init__(self, pin):
        self.buzzer = Buzzer(pin)

    def beep(self):
        self.buzzer.beep(on_time=0.2, off_time=0.2, n=3)
