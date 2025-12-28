import requests
import random
import time
import json

ACCESS_TOKEN = "bl2gaeacmc4cuiojk7su"
THINGSBOARD_HOST = "https://thingsboard.cloud"

def send_telemetry():
    url = f"{THINGSBOARD_HOST}/api/v1/{ACCESS_TOKEN}/telemetry"
    
    while True:
        # Generate data random
        temperature = round(random.uniform(20, 35), 1) 
        humidity = round(random.uniform(40, 80), 1)     
        
        data = {
            "temperature": temperature,
            "humidity": humidity
        }
        
        response = requests.post(url, json=data)
        print(f"Sent: Temp={temperature}°C, Humidity={humidity}% | Status: {response.status_code}")
        
        time.sleep(5)  

if __name__ == "__main__":
    send_telemetry()