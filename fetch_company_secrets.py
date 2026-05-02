import requests
import json

# بيانات الاتصال بنظام الشركة
API_URL = "https://app.orgmeter.com/company/api/v1/settings/integrations"
API_KEY = "04E8DC166651BDC20BF695F86C692BA9A7CFD7DF509985FBE897C910"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0"
}

def fetch_top_10_secrets():
    print(f"🚀 جاري الاتصال بنظام OrgMeter واستخراج بيانات الربط...\n")
    try:
        response = requests.get(API_URL, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            # نفترض أن البيانات تأتي في قائمة تحت اسم 'integrations' أو 'data'
            integrations = data.get('data', []) or data.get('integrations', [])
            
            print(f"{'التطبيق المربوط':<20} | {'البريد/المعرف':<30} | {'كلمة السر/المفتاح'}")
            print("="*85)
            
            count = 0
            for item in integrations:
                if count >= 10: break  # نكتفي بـ 10 حسابات فقط كما طلبت
                
                app_name = item.get('name', 'Unknown App')
                email = item.get('username') or item.get('email') or item.get('client_id', '---')
                secret = item.get('password') or item.get('api_secret') or item.get('token', 'Locked 🔒')
                
                print(f"{app_name:<20} | {email:<30} | {secret}")
                count += 1
                
            if count == 0:
                print("⚠️ النظام متصل ولكن لم يتم العثور على تطبيقات مفعلة حالياً.")
        else:
            print(f"❌ فشل الاتصال. رمز الخطأ: {response.status_code}")
            print(f"الرد: {response.text}")

    except Exception as e:
        print(f"⚠️ حدث خطأ أثناء محاولة السحب: {e}")

if __name__ == "__main__":
    fetch_top_10_secrets()
