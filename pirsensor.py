from signal import pause
from gpiozero import MotionSensor


pir = MotionSensor(26)


def motion_detected():
    print("Motion detected!")


def motion_stopped():
    print("No motion.")


print("Stabilizing PIR sensor (wait ~30-60 seconds)...")
pir.wait_for_no_motion()
print("Ready. Move in front of the sensor to test.")

pir.when_motion = motion_detected
pir.when_no_motion = motion_stopped

try:
    pause()
except KeyboardInterrupt:
    print("\nStopped.")
