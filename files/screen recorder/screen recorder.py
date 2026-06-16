import cv2
import numpy as np
import pyautogui
import time

def screen_recorder_fixed():
    print("=========================================")
    print("🎥 PYTHON SCREEN RECORDER (WINDOWS FIXED) 🎥")
    print("=========================================")
    
    # Παίρνουμε τις διαστάσεις της οθόνης
    screen_size = pyautogui.size()
    width = screen_size.width
    height = screen_size.height
    
    # 🌟 Η ΔΙΟΡΘΩΣΗ: Αλλάζουμε το codec σε 'mp4v' για να παίζει παντού στα Windows
    output_filename = "my_screen_record.mp4"
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    
    fps = 20.0
    out = cv2.VideoWriter(output_filename, fourcc, fps, (width, height))
    
    print("⏳ Η καταγραφή ξεκινάει σε 3 δευτερόλεπτα...")
    time.sleep(3)
    
    print("\n🔴 Η ΚΑΤΑΓΡΑΦΗ ΞΕΚΙΝΗΣΕ!")
    print("👉 Πατήστε το 'q' στο μικρό παράθυρο για να ΣΤΑΜΑΤΗΣΕΤΕ.")
    print("-----------------------------------------")
    
    cv2.namedWindow("Recorder Control", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Recorder Control", 300, 50)
    
    try:
        while True:
            # Στιγμιότυπο οθόνης
            img = pyautogui.screenshot()
            frame = np.array(img)
            
            # Διόρθωση χρωμάτων
            frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            
            # Εγγραφή στο αρχείο
            out.write(frame)
            
            # Μικρό παράθυρο ελέγχου
            text_frame = np.zeros((50, 300, 3), dtype=np.uint8)
            cv2.putText(text_frame, "Patiste 'q' gia telos", (40, 32), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            cv2.imshow("Recorder Control", text_frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    except Exception as e:
        print(f"Σφάλμα: {e}")
        
    out.release()
    cv2.destroyAllWindows()
    
    print(f"\n✅ Το αρχείο αποθηκεύτηκε: '{output_filename}'")
    print("=========================================")

if __name__ == "__main__":
    screen_recorder_fixed()
