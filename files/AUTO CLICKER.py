import pyautogui
import keyboard
import time

def run_autoclicker():
    print("=========================================")
    print("🖱️ PYTHON AUTO-CLICKER 🖱️")
    print("=========================================")
    
    try:
        delay = float(input("⏱️ Κάθε πόσα δευτερόλεπτα να κάνει κλικ; (π.χ. 0.5): "))
        
        print("\n🚀 Το Auto-Clicker είναι έτοιμο!")
        print("1. Βάλε το ποντίκι σου εκεί που θέλεις να κάνει κλικ.")
        print("2. Κράτα πατημένο το πλήκτρο [Space] (Κενό) για να ΞΕΚΙΝΗΣΕΙ.")
        print("3. Πατήστε το πλήκτρο [S] οποιαδήποτε στιγμή για να ΣΤΑΜΑΤΗΣΕΙ το πρόγραμμα.")
        print("-----------------------------------------")
        
        # Περιμένει να πατηθεί το Space για να αρχίσει
        keyboard.wait('space')
        print("🟢 Ξεκίνησε! Κάνει κλικ...")
        
        while True:
            # Κάνει ένα αριστερό κλικ στην τρέχουσα θέση του ποντικιού
            pyautogui.click()
            
            # Περιμένει όσο του είπες
            time.sleep(delay)
            
            # Αν ο χρήστης πατήσει 's', το πρόγραμμα κλείνει
            if keyboard.is_pressed('s'):
                print("\n🛑 Το Auto-Clicker σταμάτησε.")
                break
                
    except ValueError:
        print("❌ Παρακαλώ δώστε έγκυρο αριθμό.")

if __name__ == "__main__":
    run_autoclicker()
