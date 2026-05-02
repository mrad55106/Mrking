
#!/bin/bash

# الرابط الذي استخرجته أنت (مع تعديل بسيط ليكون قابلاً للتكرار)
URL="https://app.orgmeter.com/company/user/36846/send-welcome-email?timestamp=$(date +%s%3N)"

# الكوكيز الجديدة من أداة Eruda (انسخها بدقة من الصورة 1000066574.png)
COOKIE="AWSALB=19XSbF+278gTyD0mv2csXuYZJ0P9NtgCZYA yD3E2EE...; AWSALBCORS=19XSbF+278gTyD0mv2csXuYZJ0P9NtgCZYA yD3E2EE..."

echo "[*] جاري محاولة الإرسال باستخدام الرابط المباشر..."

curl -i -X GET "$URL" \
     -H "Cookie: $COOKIE" \
     -H "X-Requested-With: XMLHttpRequest" \
     -H "Referer: https://app.orgmeter.com/company/users" \
     -H "User-Agent: Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36"

echo -e "\n\n[*] فحص النتيجة: هل هي 200 OK؟"
