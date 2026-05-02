import piexif
from PIL import Image
import numpy as np
import cv2
import os

def process_image(input_path):
    # 1. إضافة الضجيج الرقمي (Adversarial Noise) لتجاوز أنظمة الفحص
    img = cv2.imread(input_path)
    if img is None:
        print("Error: Could not read image.jpg")
        return
    noise = np.random.normal(0, 2, img.shape).astype(np.uint8)
    adversarial_img = cv2.add(img, noise)
    temp_path = "temp_madrid.jpg"
    cv2.imwrite(temp_path, adversarial_img)

    # 2. إحداثيات ملعب سانتياغو برنابيو (مدريد)
    # Latitude: 40° 27' 11" N | Longitude: 3° 41' 18" W
    gps_ifd = {
        piexif.GPSIFD.GPSVersionID: (2, 2, 0, 0),
        piexif.GPSIFD.GPSLatitudeRef: 'N',
        piexif.GPSIFD.GPSLatitude: ((40, 1), (27, 1), (11, 1)),
        piexif.GPSIFD.GPSLongitudeRef: 'W',
        piexif.GPSIFD.GPSLongitude: ((3, 1), (41, 1), (18, 1)),
    }

    # 3. إيهام النظام بأن الجهاز المستخدم هو iPhone 15 Pro Max
    zeroth_ifd = {
        piexif.ImageIFD.Make: u"Apple",
        piexif.ImageIFD.Model: u"iPhone 15 Pro Max",
        piexif.ImageIFD.Software: u"iOS 17.2"
    }

    exif_dict = {"0th": zeroth_ifd, "GPS": gps_ifd}
    exif_bytes = piexif.dump(exif_dict)

    # حفظ الصورة النهائية بالبيانات المخفية
    final_img = Image.open(temp_path)
    final_img.save("madrid_post.jpg", exif=exif_bytes)
    print("Success! 'madrid_post.jpg' is ready. Location set to Santiago Bernabéu Stadium.")

if os.path.exists("image.jpg"):
    process_image("image.jpg")
else:
    print("Error: Please upload your image and rename it to 'image.jpg'")
