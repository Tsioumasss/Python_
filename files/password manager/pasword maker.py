
import random
import string

def advanced_password_generator():
    print("=== UPGRADED PASSWORD GENERATOR ===")
    print("Επίλεξε επίπεδο δυσκολίας:")
    print("1. Εύκολο (Μόνο μικρά γράμματα & αριθμοί - Μήκος 8)")
    print("2. Μέτριο (Μικρά, Κεφαλαία & αριθμοί - Μήκος 12)")
    print("3. Δύσκολο (Μικρά, Κεφαλαία, αριθμοί & σύμβολα - Μήκος 16)")
    
    choice = input("Δώσε την επιλογή σου (1, 2 ή 3): ")
    
    # Αρχικοποίηση των δεξαμενών χαρακτήρων
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    if choice == "1":
        pool = lowercase + digits
        length = 8
        # Εξασφαλίζουμε ότι θα έχει τουλάχιστον ένα γράμμα και έναν αριθμό
        password = [random.choice(lowercase), random.choice(digits)]
        
    elif choice == "2":
        pool = lowercase + uppercase + digits
        length = 12
        # Εξασφαλίζουμε από ένα χαρακτήρα για κάθε κατηγορία
        password = [random.choice(lowercase), random.choice(uppercase), random.choice(digits)]
        
    elif choice == "3":
        pool = lowercase + uppercase + digits + symbols
        length = 16
        # Εξασφαλίζουμε από ένα χαρακτήρα για όλες τις κατηγορίες
        password = [random.choice(lowercase), random.choice(uppercase), random.choice(digits), random.choice(symbols)]
        
    else:
        print("❌ Μη έγκυρη επιλογή! Παρακαλώ διάλεξε 1, 2 ή 3.")
        return

    # Συμπληρώνουμε το υπόλοιπο μήκος του κωδικού τυχαία από την αντίστοιχη δεξαμενή
    remaining_length = length - len(password)
    password += random.choices(pool, k=remaining_length)
    
    # Ανακατεύουμε για να μην είναι προβλέψιμη η σειρά των πρώτων χαρακτήρων
    random.shuffle(password)
    
    # Μετατροπή της λίστας σε κείμενο
    final_password = "".join(password)
    
    print("\n🔒 Ο κωδικός σου δημιουργήθηκε με ασφάλεια:")
    print(f"👉 {final_password}")
    print("\n" + "="*35)
    input("Πατήστε Enter για να κλείσετε το πρόγραμμα...")

if __name__ == "__main__":
    advanced_password_generator()
