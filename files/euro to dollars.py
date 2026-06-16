import requests

def currency_converter():
    print("=== LIVE CURRENCY CONVERTER ===")
    
    # Ζητάμε τα δεδομένα από ένα δωρεάν και αξιόπιστο API ισοτιμιών
    url = "https://open.er-api.com/v6/latest/EUR"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data["result"] == "success":
            # Παίρνουμε όλες τις ισοτιμίες με βάση το ΕΥΡΩ (EUR)
            rates = data["rates"]
            
            poso = float(input("Δώσε το ποσό σε Ευρώ (€): "))
            nomisma = input("Σε ποιο νόμισμα θέλεις τη μετατροπή; (π.χ. USD, GBP, JPY): ").upper()
            
            if nomisma in rates:
                ισοτιμία = rates[nomisma]
                apotelesma = poso * ισοτιμία
                print(f"\n💵 {poso:.2f} EUR = {apotelesma:.2f} {nomisma}")
                print(f"📊 Τρέχουσα ισοτιμία: 1 EUR = {ισοτιμία} {nomisma}")
            else:
                print("❌ Αυτό το νόμισμα δεν βρέθηκε. Δοκίμασε USD (Δολάριο) ή GBP (Λίρα).")
        else:
            print("❌ Αποτυχία λήψης δεδομένων από τον server.")
            
    except Exception as e:
        print(f"❌ Σφάλμα σύνδεσης στο ίντερνετ: {e}")
        
    print("\n" + "="*30)
    input("Πατήστε Enter για να κλείσετε το πρόγραμμα...")

if __name__ == "__main__":
    currency_converter()
