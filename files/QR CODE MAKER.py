import qrcode

def generate_qr():
    print("=========================================")
    print("📱 ΔΗΜΙΟΥΡΓΟΣ QR CODE 📱")
    print("=========================================")
    
    # Ζητάμε το link ή το κείμενο
    data = input("🔗 Δώσε το Link ή το κείμενο για το QR: ").strip()
    filename = input("💾 Δώσε όνομα για το αρχείο (π.χ. my_qr): ").strip()
    
    if not filename.endswith(".png"):
        filename += ".png"
        
    print("⏳ Δημιουργία QR Code...")
    
    # Φτιάχνουμε το QR
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    
    # Δημιουργία και αποθήκευση της εικόνας
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    
    print(f"✅ Έτοιμο! Το QR Code αποθηκεύτηκε ως '{filename}'")
    print("=========================================")

if __name__ == "__main__":
    generate_qr()
