import time
from flask import Flask, render_template, jsonify
from gpiozero import DigitalInputDevice


app = Flask(__name__)


RAIN_DO_PIN = 22
GAS_DO_PIN = 27  # CHANGE to your actual BCM GPIO pin


rain_sensor = DigitalInputDevice(
    RAIN_DO_PIN, pull_up=None, active_state=False
)


gas_sensor = DigitalInputDevice(
    GAS_DO_PIN, pull_up=None, active_state=False
)


@app.route('/')
def home():
    return render_template('index.html')




@app.route('/data')
def data():


    rain_detected = rain_sensor.is_active
    gas_detected = gas_sensor.is_active


    rain_status = "RAIN DETECTED" if rain_detected else "Dry"
    gas_status = "GAS DETECTED" if gas_detected else "Normal"


    return jsonify({
        'rain': rain_status,
        'gas': gas_status,
        'rain_detected': rain_detected,
        'gas_detected': gas_detected,
        'timestamp': time.strftime("%H:%M:%S")
    })




if __name__ == '__main__':
    try:
        app.run(host='0.0.0.0', port=5000, debug=False)
    finally:
        rain_sensor.close()
        gas_sensor.close()
