# ⚙️ Predictive Maintenance on Raspberry Pi

### Your motor shakes. Your Pi notices.

Teach it what healthy feels like, and it beeps when vibration rises above that.

**📡 Learn healthy** → **🪙 Add a coin** → **🔔 Hear the alert**

[Wiring](#-wiring) · [Get started](#-get-the-code) · [How it works](#-how-it-works) · [Shut down](#-shut-down-or-restart-the-pi)

## 🧰 What you need
Raspberry Pi 4, KY-002 vibration sensor, KY-012 buzzer, DC motor on its own batteries,
female-to-female jumper wires.

## 🔌 Wiring
**Power off and unplug the Pi first.**

| Part | Leg on the module | Pi physical pin | Pi name |
|---|---|---|---|
| Vibration sensor | S (signal) | 29 | GPIO 5 |
| Vibration sensor | middle (+) | 1 | 3.3V |
| Vibration sensor | - | 6 | Ground |
| Buzzer | S (signal) | 15 | GPIO 22 |
| Buzzer | - | 14 | Ground |
| Buzzer | middle | not connected | |

The code uses GPIO numbers; the wires go on physical pin numbers.
Pin 1 is at the SD card end of the header, on the inner row. Odd numbers run along
that row, even numbers along the outer row (type `pinout` on the Pi to see a map).

- ✅ Check the letters printed on your module.
- ⛔ Never use pins 2 or 4 (5V) for these parts.
- ⛔ Never connect the motor to the Pi.
- 📌 Tape the sensor firmly on the motor.

## 📥 Get the code
On the Pi, with internet:

    deactivate 2>/dev/null
    cd ~
    git clone https://github.com/Shree2604/predictive-maintenance-pi.git
    cd predictive-maintenance-pi

## 🚀 Five steps to your first alert
Wire the parts first. Run everything from this folder.

**1. Set up (once)**: this project has its own environment in `.venv`

    sudo apt install -y python3-venv python3-gpiozero
    python3 -m venv --system-site-packages .venv
    source .venv/bin/activate
    pip install -r requirements.txt

In every new terminal, go to this folder and run `source .venv/bin/activate`.
`--system-site-packages` lets it use the Pi's own hardware libraries.

**2. Test the vibration sensor** (motor off, tap the sensor)

    python tests/test_1_vibration.py

**3. Test the buzzer**

    python tests/test_2_buzzer.py

**4. Train on the healthy motor** (running, no coin)

    python train.py

**5. Test live**

    python test.py

Once it shows HEALTHY, switch the motor off, tape on a coin and switch it on.

🎉 **Heard the beep? Your detector works.**

Train again if you move the rig or change batteries.

## 🧠 How it works
A statistical anomaly detector: it averages vibration counts over 5 seconds and sets
limit = highest healthy average + max(2 x standard deviation, 1).
Three readings in a row above the limit raise an alert.

## ⚠️ Limits
A demo only. It detects a change in vibration, not the fault type or time to failure.

## ⏻ Shut down or restart the Pi

    sudo shutdown -h now

Wait until the green LED stops blinking before unplugging the power.

    sudo reboot

## 🔄 Updating to the latest code

    cd ~/predictive-maintenance-pi
    git pull
