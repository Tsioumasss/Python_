import os
from cryptography.fernet import Fernet


# =====================================================================
# 1. ΔΙΑΧΕΙΡΙΣΗ ΚΛΕΙΔΙΟΥ (LOAD OR CREATE KEY)
# =====================================================================
def load_or_create_key():
    """Φορτώνει το υπάρχον κλειδί ή δημιουργεί ένα νέο αν τρέχει πρώτη φορά."""
    if not os.path.exists("secret.key"):
        # Δημιουργία ολόφρεσκου κλειδιού
        key = Fernet.generate_key()
        with open("secret.key", "wb") as key_file:
            key_file.write(key)
        return key
    else:
        # Ανάγνωση του σταθερού κλειδιού που ήδη υπάρχει
        with open("secret.key", "rb") as key_file:
            return key_file.read()


# Αρχικοποίηση της κρυπτογράφησης με το σταθερό κλειδί του υπολογιστή σου
try:
    key = load_or_create_key()
    fernet = Fernet(key)
except Exception as e:
    print(f"❌ Σφάλμα κατά τη φόρτωση του κλειδιού ασφαλείας: {e}")
    exit()


# =====================================================================
# 2. ΠΡΟΣΘΗΚΗ ΝΕΟΥ ΚΩΔΙΚΟΥ (ADD PASSWORD)
# =====================================================================
def add_password():
    print("\n--- ➕ Προσθήκη Νέου Κωδικού bro ---")
    account = input("Όνομα λογαριασμού bro / Site (π.χ. Instagram, Google): ").strip()
    username = input("Όνομα χρήστη / Email: ").strip()
    password = input("Κωδικός πρόσβασης (Password): ").strip()

    if not account or not username or not password:
        print("❌ Όλα τα πεδία είναι υποχρεωτικά!")
        return

    # Κρυπτογράφηση του κωδικού
    encrypted_password = fernet.encrypt(password.encode()).decode()

    # Αποθήκευση στο αρχείο σε μορφή: Site | User | EncryptedPassword
    try:
        with open("passwords.txt", "a", encoding="utf-8") as f:
            f.write(f"{account}|{username}|{encrypted_password}\n")
        print(f"✅ Ο κωδικός για το '{account}' αποθηκεύτηκε κρυπτογραφημένος!")
    except Exception as e:
        print(f"❌ Σφάλμα κατά την αποθήκευση: {e}")


# =====================================================================
# 3. ΠΡΟΒΟΛΗ ΚΩΔΙΚΩΝ (VIEW PASSWORDS)
# =====================================================================
def view_passwords():
    print("\n--- 👁️ Προβολή Αποθηκευμένων Κωδικών ---")

    if not os.path.exists("passwords.txt") or os.stat("passwords.txt").st_size == 0:
        print("📭 Δεν υπάρχουν αποθηκευμένοι κωδικοί ακόμα.")
        return

    try:
        with open("passwords.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()

        print(f"{'Λογαριασμός':<20} | {'Username':<25} | {'Κωδικός':<20}")
        print("-" * 72)

        for line in lines:
            line = line.strip()
            if not line or "|" not in line:
                continue

            # Χωρισμός των δεδομένων
            parts = line.split("|")
            if len(parts) != 3:
                continue

            account, user, encrypted_pwd = parts

            try:
                # Αποκρυπτογράφηση
                decrypted_pwd = fernet.decrypt(encrypted_pwd.encode()).decode()
                print(f"{account:<20} | {user:<25} | {decrypted_pwd:<20}")
            except Exception:
                # Αν κάποιος κωδικός είχε γραφτεί παλαιότερα με άλλο κλειδί
                print(
                    f"{account:<20} | {user:<25} | ❌ [Σφάλμα Αποκρυπτογράφησης]"
                )

    except Exception as e:
        print(f"❌ Σφάλμα κατά την ανάγνωση του αρχείου: {e}")


# =====================================================================
# 4. ΚΥΡΙΟ ΜΕΝΟΥ (MAIN LOOP)
# =====================================================================
def main():
    while True:
        print("\n========================================")
        print("         🔐 PASSWORD MANAGER V1.0       ")
        print("========================================")
        print("1. Προσθήκη νέου κωδικού (add)")
        print("2. Προβολή κωδικών (view)")
        print("3. Έξοδος από το πρόγραμμα (q)")
        print("-" * 40)

        choice = input("Επίλεξε ενέργεια (1, 2, 3 ή add, view, q): ").strip().lower()

        if choice in ["1", "add"]:
            add_password()
        elif choice in ["2", "view"]:
            view_passwords()
        elif choice in ["3", "q", "quit"]:
            print("\n👋 Ευχαριστούμε που χρησιμοποιήσατε τον Password Manager. Safe surfing!")
            break
        else:
            print("❌ Μη έγκυρη επιλογή. Δοκίμασε ξανά bro.")


if __name__ == "__main__":
    main()
