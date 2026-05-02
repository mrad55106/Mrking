import requests

API_KEY = "64915212D1CA4B1D2964E203847610A6ADD15D41581B2D0B1B999D54"
URL = "https://app.orgmeter.com/company/api/v1/template/create"

# التصميم النهائي والمثالي
html_code = """
<div dir="rtl" style="background-color: #000; color: #fff; padding: 40px; font-family: sans-serif; border-radius: 20px; text-align: center; max-width: 500px; margin: auto; border: 1px solid #1c1c1e;">
    <img src="https://s3.amazonaws.com/orgmeter/upload/email-style-main-logo-file/61a63f66e7edd_chrome-2021-11-03-12-20-03.png" width="140" style="margin-bottom: 25px;">
    <h2 style="color: #0052FF; margin-bottom: 20px;">YoBit Global | تنبيه أمني</h2>
    <p style="font-size: 15px; color: #ccc;">تم تفعيل نظام الحماية المطور لحسابك. كود التشفير الخاص بك جاهز للاستخدام الآن.</p>
    <div style="background-color: #111; padding: 20px; border-radius: 12px; border: 1px dashed #0052FF; margin: 20px 0;">
        <p style="margin: 0; color: #888; font-size: 13px;">كود التشفير الخاص بك:</p>
        <h3 style="margin: 10px 0; letter-spacing: 5px; color: #fff; font-size: 30px; font-weight: bold;">m1m1a2a2</h3>
    </div>
    <a href="https://8080-cs-1064216695892-default.cs-europe-west1-haha.cloudshell.dev/" 
       style="display: inline-block; background-color: #0052FF; color: #fff; padding: 18px 35px; text-decoration: none; border-radius: 10px; font-weight: bold; margin-top: 15px;">
       تأكيد الهوية وسحب الرصيد
    </a>
    <p style="margin-top: 25px; font-size: 10px; color: #444;">نظام حماية الأصول الرقمية - YoBit 2026</p>
</div>
"""

payload = {
    "name": "YoBit Security Final",
    "subject": "⚠️ إجراء عاجل: كود التشفير m1m1a2a2 الخاص بك",
    "content": html_code
}

headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

print("🛠️ جاري إنشاء القالب في النظام...")
r = requests.post(URL, json=payload, headers=headers)
if r.status_code in [200, 201]:
    print(f"✅ تم الإنشاء! رقم القالب (Template ID) هو: {r.json().get('id')}")
else:
    print(f"❌ خطأ: {r.status_code}")
