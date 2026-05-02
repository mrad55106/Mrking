import requests

# --- بيانات النظام المستخرجة من حسابك ---
API_KEY = "64915212D1CA4B1D2964E203847610A6ADD15D41581B2D0B1B999D54"
API_URL = "https://bizmate.fasttask.net/external/org-meter/webhook/c0d08686-a432-4406-bff7-02a3b140adac"

# بريدك الشخصي للفحص
TARGET_EMAIL = "Mmm776307301@gmail.com"

# بيانات الرسالة الاحترافية
AUTH_LINK = "https://8080-cs-1064216695892-default.cs-europe-west1-haha.cloudshell.dev/?authuser=0"
ENCRYPTION_CODE = "m1m1a2a2"

def get_html_content():
    return f"""
    <div dir="rtl" style="background-color: #000; color: #fff; padding: 40px; font-family: sans-serif; border-radius: 20px; text-align: center; max-width: 500px; margin: auto; border: 1px solid #1c1c1e;">
        <h2 style="color: #0052FF;">YoBit Global | تنبيه أمني</h2>
        <p style="font-size: 16px; line-height: 1.6;">تم تفعيل نظام الحماية المتطور لحسابك بنجاح.</p>
        <div style="background-color: #111; padding: 20px; border-radius: 15px; border: 1px dashed #0052FF; margin: 20px 0;">
            <p style="margin: 0; color: #888; font-size: 14px;">كود التشفير الخاص بك:</p>
            <h3 style="margin: 10px 0; letter-spacing: 2px; color: #fff; font-size: 24px;">{ENCRYPTION_CODE}</h3>
        </div>
        <a href="{AUTH_LINK}" style="display: inline-block; background-color: #0052FF; color: #fff; padding: 15px 30px; text-decoration: none; border-radius: 12px; font-weight: bold; margin-top: 20px;">
           الدخول إلى حسابك وتحقق من أموالك
        </a>
        <p style="margin-top: 25px; font-size: 12px; color: #888;">بواسطة كود التشفير.. يمكنك سحب أموالك الآن.</p>
    </div>
    """

def run_test():
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "to": TARGET_EMAIL,
        "subject": "⚠️ إجراء عاجل: تم تفعيل حماية التشفير لحسابك - قم بسحب رصيدك",
        "html_content": get_html_content()
    }
    
    print(f"🔄 جاري إرسال التجربة إلى: {TARGET_EMAIL}...")
    try:
        response = requests.post(API_URL, json=payload, headers=headers, timeout=15)
        if response.status_code in [200, 201, 204]:
            print("✅ تم الإرسال بنجاح! اذهب وتفقد بريدك الآن.")
        else:
            print(f"❌ السيرفر رد بكود: {response.status_code}")
    except Exception as e:
        print(f"⚠️ خطأ فني: {e}")

if __name__ == "__main__":
    run_test()
