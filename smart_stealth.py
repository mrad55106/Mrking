import piexif
from PIL import Image
import numpy as np
import cv2
import glob
import os

# البحث عن أي صورة رفعتها
files = glob.glob("*.jpg") + glob.glob("*.png") + glob.glob("*.webp")
if not files:
    print("خطأ: لم أجد أي صورة مرفوعة. تأكد من رفع الصورة أولاً.")
    exit()

input_path = files[0]
print(f"جاري معالجة الصورة: {input_path}")

# 1. إضافة الضجيج الرقمي
img = cv2.imread(input_path)
noise = np.random.normal(0, 2, img.shape).astype(np.uint8)
adversarial_img = cv2.add(img, noise)
cv2.imwrite("temp.jpg", adversarial_img)

# 2. إحداثيات ملعب ريال مدريد (سانتياغو برنابيو)
gps_ifd = {
    piexif.GPSIFD.GPSVersionID: (2, 2, 0, 0),
    piexif.GPSIFD.GPSLatitudeRef: 'N',
    piexif.GPSIFD.GPSLatitude: ((40, 1), (27, 1), (11, 1)),
    piexif.GPSIFD.GPSLongitudeRef: 'W',
    piexif.GPSIFD.GPSLongitude: ((3, 1), (41, 1), (18, 1)),
}

# 3. بيانات جهاز آيفون 15
exif_dict = {"0th": {piexif.ImageIFD.Make: u"Apple", piexif.ImageIFD.Model: u"iPhone 15 Pro Max"}, "GPS": gps_ifd}
exif_bytes = piexif.dump(exif_dict)

# حفظ النتيجة
final_img = Image.open("temp.jpg")
final_img.save("madrid_result.jpg", exif=exif_bytes)
print("مبروك! الصورة جاهزة الآن كأنها من قلب مدريد.")
