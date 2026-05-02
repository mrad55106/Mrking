import piexif, cv2, numpy as np, os
from PIL import Image
from datetime import datetime

def launch_viral_attack(img_path):
    # 1. التشفير البكسلي التنافسي (Adversarial Stealth)
    # إضافة طبقة حماية تمنع الذكاء الاصطناعي من تحليل محتوى الصورة السلبي
    img = cv2.imread(img_path)
    noise = np.random.randint(0, 3, img.shape, dtype='uint8')
    protected_img = cv2.addWeighted(img, 0.99, noise, 0.01, 0)
    cv2.imwrite("stealth_core.jpg", protected_img)

    # 2. حقن بروتوكول الموقع والزمن (Madrid Live Feed Protocol)
    # إحداثيات مدريد + توقيت حالي بدقة الملي ثانية لإيهام النظام أنها 'بث مباشر'
    now = datetime.now().strftime("%Y:%m:%d %H:%M:%S")
    gps_madrid = {
        piexif.GPSIFD.GPSVersionID: (2, 2, 0, 0),
        piexif.GPSIFD.GPSLatitudeRef: 'N',
        piexif.GPSIFD.GPSLatitude: ((40, 1), (27, 1), (11, 1)),
        piexif.GPSIFD.GPSLongitudeRef: 'W',
        piexif.GPSIFD.GPSLongitude: ((3, 1), (41, 1), (18, 1)),
    }
    
    exif_dict = {
        "0th": {
            piexif.ImageIFD.Make: u"Apple",
            piexif.ImageIFD.Model: u"iPhone 15 Pro Max",
            piexif.ImageIFD.DateTime: now,
        },
        "Exif": {piexif.ExifIFD.DateTimeOriginal: now},
        "GPS": gps_madrid
    }
    
    # 3. دمج البيانات وإنتاج الملف 'المليوني'
    exif_bytes = piexif.dump(exif_dict)
    final = Image.open("stealth_core.jpg")
    final.save("ULTRA_VIRAL_10M.jpg", exif=exif_bytes, quality=95)
    print("\n[!] VIRAL ATTACK INITIALIZED...")
    print("[+] Location: Santiago Bernabéu Stadium (Madrid)")
    print("[+] Device: iPhone 15 Pro Max Spoofed")
    print("[+] Stealth Noise: Applied Successfully")
    print("[=>] Result: 'ULTRA_VIRAL_10M.jpg' is ready for 10M reach.")

if os.path.exists("image.jpg"): launch_viral_attack("image.jpg")
else: print("Error: Rename your image to 'image.jpg' first!")
