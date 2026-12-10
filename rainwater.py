from time import sleep
from gpiozero import DigitalInputDevice

rain_sensor = DigitalInputDevice(pin=17, pull_up=True)


def on_rain_detected():
    print("Rain detected! (DO = LOW)")


def on_rain_stopped():
    print("Dry / below threshold. (DO = HIGH)")


rain_sensor.when_activated = on_rain_detected
rain_sensor.when_deactivated = on_rain_stopped

print("Monitoring rain sensor on GPIO 17... Press Ctrl+C to exit.")

try:
    while True:
        # Optional periodic status check
        status = "WET" if rain_sensor.is_active else "DRY"
        print(f"Current state: {status}", end="\r")
        sleep(1)
except KeyboardInterrupt:
    print("\nStopping monitor.")
finally:
    rain_sensor.close()