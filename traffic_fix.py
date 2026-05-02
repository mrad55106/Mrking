import requests
import threading
import time

url = "https://8080-cs-1064216695892-default.cs-europe-west1-haha.cloudshell.dev/?authuser=0"

def send_requests():
    headers = {'User-Agent': 'Mozilla/5.0'}
    while True:
        try:
            requests.get(url, headers=headers, timeout=5)
        except:
            pass

for i in range(100):
    t = threading.Thread(target=send_requests)
    t.daemon = True
    t.start()

print("🚀 Success! Traffic is running in background...")
while True:
    time.sleep(10)
