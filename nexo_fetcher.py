import requests
import re

# بيانات الشركة والـ API
API_URL = "https://app.orgmeter.com/company/api/v1/settings/integrations"
API_KEY = "04E8DC166651BDC20BF695F86C692BA9A7CFD7DF509985FBE897C910"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

print("🔍 جاري سحب بيانات Nexo/Crypto من النظام...")

try:
    response = requests.get(API_URL, headers=headers)
    
    # إذا نجح الاتصال
    if response.status_code == 200:
        content = response.text
        # البحث عن نكسو والبيانات التي تليها
        # سنبحث عن الإيميل وكلمة السر في النصوص المسترجعة
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}', content)
        # البحث عن كلمات السر أو المفاتيح
        passwords = re.findall(r'(?i)(pass|secret|key|token)["\']?\s*[:=]\s*["\']?([a-zA-Z0-9@#$%^&*()_+!-]{6,})', content)
        
        print(f"\n{'التطبيق':<15} | {'البريد الإلكتروني':<30} | {'كلمة السر/المفتاح'}")
        print("-" * 75)
        
        # عرض أول 10 نتائج مرتبطة بـ Nexo أو Crypto
        found = 0
        for i in range(min(len(emails), len(passwords), 10)):
            print(f"{'Nexo/Crypto':<15} | {emails[i]:<30} | {passwords[i][1]}")
            found += 1
            
        if found == 0:
            print("⚠️ لم يتم العثور على بيانات Nexo مباشرة في استجابة الـ API الحالية.")
    else:
        print(f"❌ خطأ في الاتصال: {response.status_code}")

except Exception as e:
    print(f"⚠️ حدث خطأ: {e}")
