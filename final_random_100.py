import os
import re
import random

# أنماط البحث عن الإيميلات وكلمات السر
EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}'
PASS_PATTERN = r'(?i)(?:password|secret|api_key|token|auth|key|pass)\s*[:=]\s*["\']?([a-zA-Z0-9@#$%^&*()_+!-]{5,})["\']?'

all_creds = []

# تحديد الملفات التي استخرجناها سابقاً والتي ظهرت في صورك
target_files = ['final_clean_passwords.txt', 'all_credentials_safe.txt', 'final_passwords_list.txt']

print("🎲 جاري اختيار 100 عينة عشوائية تحتوي على إيميل وكلمة سر...")

for filename in target_files:
    if os.path.exists(filename):
        with open(filename, 'r', errors='ignore') as f:
            lines = f.readlines()
            for line in lines:
                emails = re.findall(EMAIL_PATTERN, line)
                passwords = re.findall(PASS_PATTERN, line)
                
                # نأخذ السطر فقط إذا وجدنا فيه إيميل وكلمة سر معاً أو كلمة سر قوية
                if passwords:
                    email_val = emails[0] if emails else "--- (System Account)"
                    pass_val = passwords[0][1] if isinstance(passwords[0], tuple) else passwords[0]
                    
                    all_creds.append({
                        "file": filename,
                        "email": email_val,
                        "password": pass_val
                    })

# التأكد من العشوائية واختيار 100 فقط
if len(all_creds) > 100:
    final_selection = random.sample(all_creds, 100)
else:
    final_selection = all_creds

# عرض الجدول النهائي
print(f"\n{'التطبيق/المصدر':<25} | {'البريد الإلكتروني':<35} | {'كلمة السر'}")
print("-" * 90)

with open("RANDOM_100_FINAL.txt", "w") as out:
    for item in final_selection:
        row = f"{item['file'][:20]:<25} | {item['email'][:33]:<35} | {item['password']}"
        print(row)
        out.write(row + "\n")

print(f"\n✅ تم استخراج {len(final_selection)} نتيجة عشوائية وحفظها في: RANDOM_100_FINAL.txt")
