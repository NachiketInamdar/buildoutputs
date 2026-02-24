import requests
import time

time.sleep(5)  # wait for server to start

response = requests.get("http://server:5000")
print("Response from server:")
print(response.text)