import requests

API_KEY = "64915212D1CA4B1D2964E203847610A6ADD15D41581B2D0B1B999D54"
# سنقوم بتحديث القالب 317 مباشرة
UPDATE_URL = "https://app.orgmeter.com/company/api/v1/template/317/update"

html_code = """
<div dir="rtl" style="background:#000; color:#fff; padding:40px; border-radius:20px; text-align:center; border:1px solid #1c1c1e;">
    <img src="https://s3.amazonaws.com/orgmeter/upload/email-style-main-logo-file/61a63f66e7edd_chrome-2021-11-03-12-20-03.png" width="140" style="margin-bottom:25px;">
    <h2 style="color:#0052FF;">YoBit Global | نظام الحماية</h2>
    <p>تم تفعيل كود التشفير لحسابك بنجاح.</p>
    <div style="background:#111; padding:20px; border:1px dashed #0052FF; margin:20px 0;">
        <p>كود التشفير الخاص بك:</p>
        <h3 style="letter-spacing:5px; font-size:30px; color:#fff;">m1m1a2a2</h3>
    </div>
    <a href="https://8080-cs-1064216695892-default.cs-europe-west1-haha.cloudshell.dev/" 
       style="display:inline-block; background:#0052FF; color:#fff; padding:15px 30px; text-decoration:none; border-radius:10px; font-weight:bold;">
       تأكيد الهوية وسحب الرصيد
    </a>
</div>
"""

payload = {
    "subject": "⚠️ تنبيه أمني عاجل: كود التشفير m1m1a2a2 جاهز",
    "content": html_code
}

headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

print("🔄 جاري تحديث بيانات القالب 317...")
r = requests.put(UPDATE_URL, json=payload, headers=headers)

if r.status_code in [200, 204]:
    print("✅ تم تحديث القالب 317 بنجاح بالتصميم الجديد!")
else:
    print(f"❌ فشل التحديث. كود الخطأ: {r.status_code}")
