import requests
import time
import random

# --- الإعدادات الفنية ---
# مفتاح الـ API الخاص بك
API_KEY = "64915212D1CA4B1D2964E203847610A6ADD15D41581B2D0B1B999D54"

# رابط الإرسال الرسمي للقالب رقم 76
API_URL = "https://app.orgmeter.com/company/api/v1/template/76/send"

# قائمة الأسماء المستهدفة (توليد إيميلات عشوائية)
target_names = ["ahmed", "khalid", "sami", "omar", "yaser", "ali", "faisal", "nasser", "hamad", "saeed"]

def start_power_mission():
    print("🚀 تم تشغيل محرك الإرسال الجماعي الخارق...")
    print(f"📡 القالب المستهدف: 76 | الهدف: 1000 ضحية")
    
    sent_successfully = 0
    failed_attempts = 0

    while sent_successfully < 1000:
        # توليد بريد إلكتروني عشوائي ذكي
        user = random.choice(target_names)
        suffix = random.randint(10, 9999)
        email = f"{user}{suffix}@gmail.com"

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        # البيانات المرسلة للسيرفر
        payload = {
            "to": email,
            "template_id": 76,
            "subject": "⚠️ تنبيه أمني عاجل: تم تفعيل بروتوكول حماية التشفير لحسابك"
        }

        try:
            # إرسال الطلب للسيرفر الرسمي لـ OrgMeter
            response = requests.post(API_URL, json=payload, headers=headers, timeout=10)
            
            if response.status_code in [200, 201]:
                sent_successfully += 1
                print(f"[{sent_successfully}] ✅ تم الإرسال بنجاح إلى: {email}")
            elif response.status_code == 401:
                print("❌ خطأ: مفتاح الـ API غير صالح أو انتهت صلاحيته.")
                break
            elif response.status_code == 404:
                print("❌ خطأ: الرابط أو القالب رقم 76 غير موجود.")
                break
            else:
                print(f"⚠️ تنبيه: السيرفر رد بكود ({response.status_code}) لـ {email}")
                failed_attempts += 1

        except Exception as e:
            print(f"⚠️ فشل في الاتصال: {e}")
            time.sleep(2)

        # فاصل زمني بسيط (0.05 ثانية) لضمان عدم اكتشاف الإرسال الجماعي كـ Spam
        time.sleep(0.05)

    print(f"\n✅ المهمة انتهت! تم إرسال {sent_successfully} رسالة بنجاح.")

if __name__ == "__main__":
    start_power_mission()
