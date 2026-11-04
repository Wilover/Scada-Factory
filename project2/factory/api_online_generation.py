import random
import requests
import time
from datetime import datetime, timedelta

URL = 'http://127.0.0.1:8000/factory/api/sensordata/create/'

# Physically grounded simulation intervals for industrial equipment.
# t - temperature, °C
# s - speed, m/sec
# p - power consumption of separator / Metso equipment, kW
# h - moisture of finished ilmenite concentrate, %
# v - vibration velocity, mm/sec
sensor_type_intervals = {
    't': [30, 50],
    's': [2, 5],
    'p': [75, 260],
    'h': [0.1, 2.0],
    'v': [0, 50],
}

sensor_types = {
    1: 's',
    2: 'h',
    3: 'p',
    4: 't',
    5: 'h',
    6: 'v',
}

data_log = []
start_time = datetime.now()
clear_interval = timedelta(minutes=30)

while True:
    sensor_id = random.choice(list(sensor_types.keys()))
    sensor_type = sensor_types[sensor_id]
    interval = sensor_type_intervals[sensor_type]
    value = round(random.uniform(*interval), 3)

    data = {
        'sensor': sensor_id,
        'value': value,
    }

    try:
        response = requests.post(URL, json=data, timeout=2)
        print(response.status_code, data)
    except Exception as e:
        print(e)

    data_log.append(data)

    if datetime.now() - start_time >= clear_interval:
        print('\n--- clearing data log ---\n')
        data_log.clear()
        start_time = datetime.now()

    time.sleep(1)