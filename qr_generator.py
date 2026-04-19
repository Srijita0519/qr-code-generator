import qrcode

data = input("Enter text or URL to generate QR code: ")

qr = qrcode.make(data)

filename = "qrcode.png"
qr.save(filename)

print(f"QR Code saved as '{filename}'")