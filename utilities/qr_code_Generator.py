"""Create a QR code image from any text or link. Needs: pip install qrcode[pil]"""
import qrcode

data = input("Enter the text or link: ").strip()
if not data:
    raise SystemExit("Nothing to encode.")

img = qrcode.make(data)
img.save("my_qrcode.png")
print("QR Code saved as my_qrcode.png")
