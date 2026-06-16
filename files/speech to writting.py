import speech_recognition as sr

def speech_to_text():
    # Δημιουργία ενός αντικειμένου αναγνώρισης φωνής
    recognizer = sr.Recognizer()
    
    # === ΟΙ ΝΕΕΣ ΡΥΘΜΙΣΕΙΣ ΓΙΑ ΝΑ ΜΗΝ ΣΕ ΚΟΒΕΙ ===
    # Πόσα δευτερόλεπτα ησυχίας να περιμένει ΠΡΙΝ θεωρήσει ότι σταμάτησες να μιλάς (π.χ. 2 δευτερόλεπτα)
    recognizer.pause_threshold = 2.0 
    
    print("=== SPEECH TO TEXT (GREEK) ===")
    print("🎤 Παρακαλώ σιγουρέψου ότι το μικρόφωνό σου είναι ανοιχτό.")
    input("Πατήστε Enter για να ξεκινήσει η εγγραφή και μιλήστε...")
    
    with sr.Microphone() as source:
        print("\n🤫 Ησυχία... Ρύθμιση θορύβου περιβάλλοντος...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        
        print("🎙️ Ακούω... Μιλήστε τώρα! (Μπορείτε να κάνετε και μικρές παύσεις)")
        
        # Ακούει τη φωνή σου χωρίς να βιάζεται να κλείσει
        audio_data = recognizer.listen(source)
        print("⌛ Επεξεργασία και μετάφραση της φωνής σε κείμενο...")
        
        try:
            # Στέλνει τον ήχο στην Google για αναγνώριση στα Ελληνικά ('el-GR')
            text = recognizer.recognize_google(audio_data, language="el-GR")
            print("\n📝 Είπες:")
            print(f"» {text}")
            
        except sr.UnknownValueError:
            print("\n❌ Δεν κατάλαβα τι είπες. Μήπως δεν μίλησες καθαρά;")
        except sr.RequestError:
            print("\n❌ Σφάλμα σύνδεσης. Χρειάζεται ίντερνετ για την αναγνώριση.")

    print("\n" + "="*30)
    input("Πατήστε Enter για να κλείσετε το πρόγραμμα...")

if __name__ == "__main__":
    speech_to_text()
