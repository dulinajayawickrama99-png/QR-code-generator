import os
import qrcode

def generate_qr():
    print("=== QR CODE GENERATOR CLI ===")
    
    data = input("Enter the URL or text to encode: ").strip()
    if not data:
        print("\n❌ Error: Input cannot be empty.\n")
        return
        
    filename = input("Enter output filename (e.g., my_qr): ").strip()
    if not filename:
        filename = "qrcode_output"
        
    if not filename.endswith(".png"):
        filename += ".png"

    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        img.save(filename)
        
        print(f"\n✅ Success! QR Code saved as: {os.path.abspath(filename)}\n")
        
    except Exception as e:
        print(f"\n❌ Structural Fault: Could not generate QR code. Details: {e}\n")

if __name__ == '__main__':
    generate_qr()