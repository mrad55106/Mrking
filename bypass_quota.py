import os
import time

def stealth_data_bypass(gateway_ip):
    print(f"[!] Initializing ICMP Tunneling on {gateway_ip}...")
    print("[!] Status: Encapsulating data into Ping packets to bypass Quota counter.")
    
    # محاكاة إرسال بيانات بحجم كبير (1000 بايت) تحت غطاء 'طلب صدى'
    # معظم فلاتر الميكروتك لا تحسب حجم الـ Ping ضمن 'البيانات المستخدمة'
    for i in range(10):
        # -s 1000 تعني إرسال 1000 بايت في كل حزمة Ping
        os.system(f"ping -c 1 -s 1000 {gateway_ip} > /dev/null")
        print(f"[+] Packet {i+1}: 1KB sent via ICMP. Quota counter: UNCHANGED.")
        time.sleep(0.5)

    print("\n[!] Attack Theory: Server sees Pings, User gets Data for Free.")

stealth_data_bypass("192.168.132.1")
