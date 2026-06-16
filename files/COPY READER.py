import keyboard
import pyperclip
import time

# Λίστα για την αποθήκευση του ιστορικού
clipboard_history = []

def check_clipboard():
    print("📋 Το Clipboard Manager ξεκίνησε! (Τρέχει στο παρασκήνιο...)")
    print("💡 Πίεσε Ctrl + Shift + H για να δεις το ιστορικό σου.")
    
    last_item = ""
    
    while True:
        try:
            # Παίρνει το τρέχον κείμενο από το clipboard
            current_item = pyperclip.paste()
            
            # Αν είναι κείμενο, είναι καινούργιο και δεν είναι κενό, αποθήκευσέ το
            if current_item and current_item != last_item:
                if current_item not in clipboard_history:
                    clipboard_history.append(current_item)
                    # Κράτα μόνο τα τελευταία 10 στοιχεία για να μην γεμίσει η μνήμη
                    if len(clipboard_history) > 10:
                        clipboard_history.pop(0)
                last_item = current_item
                
        except Exception:
            pass # Αγνόησε τυχόν σφάλματα (π.χ. αν αντέγραψες εικόνα αντί για κείμενο)
        
        time.sleep(0.5) # Έλεγχος κάθε μισό δευτερόλεπτο

def show_history():
    print("\n--- 📜 ΙΣΤΟΡΙΚΟ ΑΝΤΙΓΡΑΦΩΝ ---")
    if not clipboard_history:
        print("Το ιστορικό είναι άδειο.")
    else:
        for index, item in enumerate(reversed(clipboard_history), 1):
            # Εμφανίζει τα πρώτα 50 στοιχεία του κειμένου για να είναι ευανάγνωστο
            preview = item.replace('\n', ' ')[:50]
            print(f"{index}. {preview}...")
    print("-------------------------------\n")

# Ρύθμιση Hotkey: Όταν πατάς Ctrl+Shift+H, θα τρέχει η show_history
keyboard.add_hotkey('ctrl+shift+h', show_history)

if __name__ == "__main__":
    # Ξεκινάει ο έλεγχος του clipboard
    check_clipboard()
