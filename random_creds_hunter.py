import os
import re
import time
import random

# --- الإعدادات ---
SEARCH_DIR = "." 
HOURS_24 = 24 * 3600
CURRENT_TIME = time.time()
OUTPUT_FILE = "random_100_results.txt"

# أنماط البحث
EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}'
# نمط مطور لجلب كلمة السر والقيمة التي بعدها مباشرة
PASS_PATTERN = r'(?i)(password|secret|api_key|token|auth|key|pass)\s*[:=]\s*["\']?([a-zA-Z0-9@#$%^&*()_+!-]{5,})["\']?'

all_found = []

print("🎲 جاري البحث عن البيانات واختيار 100 عينة عشوائية من آخر 24 ساعة...")

for root, dirs, files in os.walk(SEARCH_DIR):
    dirs[:] = [d for d in dirs if d not in ['.local', '.cache', 'node_modules', 'site-packages', 'dist-info', '.git']]
    
    for file in files:
        file_path = os.path.join(root, file)
        try:
            if (CURRENT_TIME - os.path.getmtime(file_path)) <= HOURS_24:
                with open(file_path, 'r', errors='ignore') as f:
                    lines = f.readlines()
                    for line in lines:
                        emails = re.findall(EMAIL_PATTERN, line)
                        passwords = re.findall(PASS_PATTERN, line)
                        
                        if emails or passwords:
                            all_found.append({
                                "app": file,
                                "email": emails[0] if emails else "---",
                                "pass": passwords[0][1] if passwords else "---"
                            })
        except: continue

# --- التميز العشوائي ---
if len(all_found) > 100:
    final_selection = random.sample(all_found, 100)
else:
    final_selection = all_found
    random.shuffle(final_selection)

# --- حفظ الجدول النهائي ---
with open(OUTPUT_FILE, 'w') as out:
    header = f"{'التطبيق/الملف':<25} | {'البريد الإلكتروني':<35} | {'كلمة السر/المفتاح'}"
    out.write(header + "\n" + "="*95 + "\n")
    print("\n" + header)
    print("="*95)
    
    for item in final_selection:
        row = f"{item['app']:<25} | {item['email']:<35} | {item['pass']}"
        out.write(row + "\n")
        print(row)

print(f"\n✅ اكتمل الصيد! تم اختيار {len(final_selection)} حساب عشوائياً وحفظها في: {OUTPUT_FILE}")
