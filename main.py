import qrcode


url = input("enter the URL: ").strip()

file_path = "C:\\Users\]Dell\\qrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
image.save(file_path)

print("QR code was generated")