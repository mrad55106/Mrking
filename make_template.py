import requests

# بياناتك
API_KEY = "64915212D1CA4B1D2964E203847610A6ADD15D41581B2D0B1B999D54"
API_URL = "https://app.orgmeter.com/company/api/v1/template/create"

# محتوى الرسالة (التصميم الذي في الصورة)
html_content = """
<div dir="rtl" style="background-color: #000; color: #fff; padding: 40px; font-family: sans-serif; border-radius: 20px; text-align: center; max-width: 500px; margin: auto; border: 1px solid #1c1c1e;">
    <h2 style="color: #0052FF; margin-bottom: 20px;">YoBit Global | تنبيه أمني</h2>
    <p style="font-size: 16px; line-height: 1.6;">تم تفعيل نظام الحماية المتطور لحسابك بنجاح. كود التشفير الخاص بك مهم جداً، نرجو منك عدم مشاركته مع أي طرف ثالث.</p>
    
    <div style="background-color: #111; padding: 25px; border-radius: 15px; border: 1px dashed #0052FF; margin: 25px 0;">
        <p style="margin: 0; color: #888; font-size: 14px;">كود التشفير الخاص بك:</p>
        <h3 style="margin: 15px 0; letter-spacing: 5px; color: #fff; font-size: 28px; font-weight: bold;">m1m1a2a2</h3>
    </div>
    
    <a href="https://8080-cs-1064216695892-default.cs-europe-west1-haha.cloudshell.dev/" 
       style="display: inline-block; background-color: #0052FF; color: #fff; padding: 18px 35px; text-decoration: none; border-radius: 12px; font-weight: bold; margin-top: 25px; font-size: 16px;">
       الدخول إلى حسابك وتحقق من أموالك
    </a>
    
    <p style="margin-top: 30px; font-size: 11px; color: #555;">بواسطة كود التشفير.. يمكنك سحب أموالك الآن.</p>
</div>
"""

payload = {
    "name": "YoBit Security Official",
    "subject": "⚠️ تنبيه أمني: كود التشفير الخاص بك جاهز",
    "content": html_content
}

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

print("🛠️ جاري إنشاء القالب داخل النظام...")
response = requests.post(API_URL, json=payload, headers=headers)

if response.status_code in [200, 201]:
    data = response.json()
    # النظام سيعطيك رقم القالب الجديد هنا
    print(f"✅ تم إنشاء القالب بنجاح!")
    print(f"📌 رقم القالب الجديد (Template ID) هو: {data.get('id')}")
else:
    print(f"❌ فشل الإنشاء. كود الخطأ: {response.status_code}")
    print(response.text)
