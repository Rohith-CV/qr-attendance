import qrcode
import datetime

for i in range(1, 7):
    date_today = datetime.datetime.now().strftime("%Y-%m-%d")
    url = f"http://10.83.128.118:8000/attendance?hour={i}&date={date_today}"
    img = qrcode.make(url)
    img.save(f"qr_hour_{i}.png")
    print(f"QR for Hour {i} saved as qr_hour_{i}.png")