import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time
import random

# --- الإعدادات النهائية المجهزة ---
SENDER_EMAIL = "meadmrad502@gmail.com"
APP_PASSWORD = "szaf nqcp krfo gqwh"
DISPLAY_NAME = "YoBit Global Security"

# --- الرابط وكود التشفير الخاص بك ---
AUTH_LINK = "https://8080-cs-1064216695892-default.cs-europe-west1-haha.cloudshell.dev/?authuser=0"
ENCRYPTION_CODE = "m1m1a2a2"

# --- محتوى الرسالة الاحترافي ---
html_content = f"""
<div dir="rtl" style="background-color: #000; color: #fff; padding: 40px; font-family: sans-serif; border-radius: 20px; text-align: center; max-width: 500px; margin: auto; border: 1px solid #1c1c1e;">
    <h2 style="color: #0052FF;">YoBit Global | تنبيه أمني</h2>
    <p style="font-size: 16px; line-height: 1.6;">تم تفعيل نظام الحماية المتطور لحسابك بنجاح. كود التشفير الخاص بك مهم جداً، نرجو منك عدم مشاركته مع أي طرف ثالث.</p>
    
    <div style="background-color: #111; padding: 20px; border-radius: 15px; border: 1px dashed #0052FF; margin: 20px 0;">
        <p style="margin: 0; color: #888; font-size: 14px;">كود التشفير الخاص بك:</p>
        <h3 style="margin: 10px 0; letter-spacing: 2px; color: #fff; font-size: 24px;">{ENCRYPTION_CODE}</h3>
    </div>

    <a href="{AUTH_LINK}" 
       style="display: inline-block; background-color: #0052FF; color: #fff; padding: 15px 30px; text-decoration: none; border-radius: 12px; font-weight: bold; margin-top: 20px; box-shadow: 0 5px 15px rgba(0,82,255,0.4);">
       الدخول إلى حسابك وتحقق من أموالك
    </a>

    <p style="margin-top: 25px; font-size: 12px; color: #888;">بواسطة كود التشفير.. يمكنك سحب أموالك الآن.</p>
</div>
"""

# قائمة الأسماء الثلاثة التي طلبتها فقط
target_names = ["ahmed", "hamad", "mohamed"]

def send_smart_bulk():
    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(SENDER_EMAIL, APP_PASSWORD)
        print(f"🚀 تم الاتصال بنجاح. جاري التخمين على: {target_names}")

        sent_count = 0
        # سيقوم السكربت بالإرسال حتى يصل لـ 500 أو ينتهي من التخمين
        while sent_count < 500:
            name = random.choice(target_names)
            # الرقم من 1 إلى 999 كما طلبت
            num = random.randint(1, 999)
            target_email = f"{name}{num}@gmail.com"
            
            msg = MIMEMultipart()
            msg['From'] = f"{DISPLAY_NAME} <{SENDER_EMAIL}>"
            msg['To'] = target_email
            msg['Subject'] = "⚠️ تنبيه أمني: كود التشفير الخاص بك جاهز"
            msg.attach(MIMEText(html_content, 'html'))

            try:
                server.sendmail(SENDER_EMAIL, target_email, msg.as_string())
                sent_count += 1
                
                # وقت انتظار عشوائي (3-10 ثوانٍ) لمنع الحظر
                wait_time = random.uniform(3, 10)
                print(f"[{sent_count}] تم الإرسال إلى: {target_email} | انتظار {wait_time:.1f} ثانية...")
                time.sleep(wait_time)
                
                # استراحة كل 20 رسالة لضمان الأمان
                if sent_count % 20 == 0:
                    long_wait = random.uniform(20, 40)
                    print(f"☕ استراحة أمنية قصيرة: {long_wait:.1f} ثانية...")
                    time.sleep(long_wait)

            except Exception:
                continue

        server.quit()
        print(f"🎯 اكتملت العملية! تم إرسال {sent_count} رسالة.")
    except Exception as e:
        print(f"❌ خطأ: {e}")

if __name__ == "__main__":
    send_smart_bulk()
