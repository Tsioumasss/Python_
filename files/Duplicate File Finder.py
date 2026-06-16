import hashlib
import os


def calculate_hash(file_path):
    # Υπολογίζει το MD5 hash του αρχείου για να δούμε αν το περιεχόμενο είναι ίδιο
    hasher = hashlib.md5()
    try:
        with open(file_path, "rb") as f:
            buf = f.read(4096)
            while len(buf) > 0:
                hasher.update(buf)
                buf = f.read(4096)
        return hasher.hexdigest()
    except Exception:
        return None


def find_duplicates():
    print("=== 🔍 DUPLICATE FILE FINDER ===")
    folder = input("Δώσε τη διαδρομή του φακέλου για σκανάρισμα: ").strip().strip('"')

    if not os.path.isdir(folder):
        print("❌ Ο φάκελος δεν υπάρχει!")
        return

    print("\n⏳ Σκανάρισμα αρχείων... Αυτό μπορεί να πάρει λίγο χρόνο...")

    hashes = {}  # {hash_value: file_path}
    duplicates = []

    for dirpath, _, filenames in os.walk(folder):
        for filename in filenames:
            full_path = os.path.join(dirpath, filename)
            file_hash = calculate_hash(full_path)

            if file_hash:
                if file_hash in hashes:
                    # Αν το hash υπάρχει ήδη, σημαίνει ότι το αρχείο είναι διπλό
                    duplicates.append((full_path, hashes[file_hash]))
                else:
                    hashes[file_hash] = full_path

    # Εμφάνιση αποτελεσμάτων
    if duplicates:
        print(f"\n📢 Βρέθηκαν {len(duplicates)} διπλά αρχεία:\n")
        for dup, original in duplicates:
            print(f"Διπλό:    {dup}")
            print(f"Αρχικό:   {original}")
            print("-" * 40)
    else:
        print("\n✅ Δεν βρέθηκαν διπλά αρχεία στον φάκελο!")

    print("\n" + "=" * 45)
    input("Πατήστε Enter για να κλείσετε...")


if __name__ == "__main__":
    find_duplicates()
