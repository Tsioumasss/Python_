import os
import yt_dlp

def download_youtube_video():
    print("=========================================")
    print("📥 YOUTUBE DOWNLOADER (DESKTOP SAVER) 📥")
    print("=========================================")
    
    # Ζητάμε το link από τον χρήστη
    url = input("🔗 Δώσε το URL του YouTube βίντεο: ").strip()
    
    if not url:
        print("❌ Δεν έδωσες link!")
        return

    # 🌟 Η ΜΕΓΑΛΗ ΑΛΛΑΓΗ: Βρίσκουμε τη διαδρομή για την Επιφάνεια Εργασίας (Desktop) σου
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    
    # Ρυθμίσεις για το κατέβασμα
    ydl_opts = {
        # Αναγκάζουμε το αρχείο να αποθηκευτεί στο Desktop με το όνομα του βίντεο
        'outtmpl': os.path.join(desktop_path, '%(title)s.%(ext)s'),
        # Κατεβάζει την καλύτερη έτοιμη ποιότητα που περιέχει ήδη ήχο και εικόνα μαζί
        'format': 'best', 
    }
    
    print("\n⏳ Γίνεται έναρξη λήψης... Παρακαλώ περιμένετε...")
    
    try:
        # Εκτέλεση του κατεβάσματος
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
            
        print("\n-----------------------------------------")
        print("✅ Η λήψη ολοκληρώθηκε με επιτυχία!")
        print(f"📂 Το βίντεο βρίσκεται στην Επιφάνεια Εργασίας σου (Desktop).")
        print("=========================================")
        
    except Exception as e:
        print(f"\n❌ Προέκυψε σφάλμα κατά τη λήψη: {e}")

if __name__ == "__main__":
    download_youtube_video()
