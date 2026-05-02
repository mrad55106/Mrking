import piexif, cv2, numpy as np, os
from PIL import Image
from datetime import datetime

def launch_viral_attack(img_path):
    # 1. معالجة وتصغير الحجم برمجياً
    img = cv2.imread(img_path)
    
    # تصغير الأبعاد قليلاً لجعلها مثالية للجوال (1080 بكسل عرض)
    height, width = img.shape[:2]
    max_width = 1080
    if width > max_width:
        ratio = max_width / float(width)
        img = cv2.resize(img, (max_width, int(height * ratio)), interpolation=cv2.INTER_AREA)

    # 2. إضافة الضجيج الرقمي (بنسبة أقل لتقليل حجم البيانات)
    noise = np.random.randint(0, 2, img.shape, dtype='uint8')
    protected_img = cv2.addWeighted(img, 0.99, noise, 0.01, 0)
    cv2.imwrite("stealth_small.jpg", protected_img, [cv2.IMWRITE_JPEG_QUALITY, 85])

    # 3. حقن الموقع (ملعب ريال مدريد) والزمن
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
    
    exif_bytes = piexif.dump(exif_dict)
    final = Image.open("stealth_small.jpg")
    
    # الحفظ النهائي مع ضغط متقدم
    final.save("VIRAL_LITE_10M.jpg", "JPEG", exif=exif_bytes, quality=75, optimize=True)
    print("\n[!] SUCCESS: Viral Image Optimized for 10M Reach.")
    print(f"[+] Final File: VIRAL_LITE_10M.jpg (Size Reduced)")

if os.path.exists("image.jpg"): launch_viral_attack("image.jpg")
else: print("Error: Rename your image to 'image.jpg' first!")
