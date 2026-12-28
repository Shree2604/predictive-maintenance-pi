"""Learn how the healthy motor vibrates and save the limit."""
import config
from pdm import model
from pdm.sensor import VibrationSensor

sensor = VibrationSensor(config.VIBRATION_PIN)
input("Run the HEALTHY motor, then press Enter...")
values = []
for i in range(config.LEARN_SECONDS):
    values.append(sensor.read())
    print(f"Learning {i + 1}/{config.LEARN_SECONDS}  vib={values[-1]}")
limit = model.learn_limit(values, config.WINDOW)
model.save(config.MODEL_FILE, limit)
print(f"Saved limit {limit:.1f}. Now run: python test.py")
