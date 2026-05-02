import requests
import threading
import time

url = "https://8080-cs-1064216695892-default.cs-europe-west1-haha.cloudshell.dev/?authuser=0"

def send_requests():
    while True:
        try:
            response = requests.get(url)
            print(f"تم إرسال زيارة بنجاح: {response.status_code}")
        except:
            pass

# تشغيل 50 خيط (Thread) لزيادة السرعة القصوى
for i in range(50):
    thread = threading.Thread(target=send_requests)
    thread.daemon = True
    thread.start()

while True:
    time.sleep(1)
