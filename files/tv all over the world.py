
import os
import subprocess
import requests
import tkinter as tk
from tkinter import messagebox, ttk

class TVApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python TV Launcher")
        self.root.geometry("400x500")
        
        print("⏳ Φόρτωση καναλιών από το ίντερνετ...")
        self.channels = self.load_channels()
        
        if not self.channels:
            messagebox.showerror("Error", "Δεν μπόρεσαν να φορτώσουν τα κανάλια.")
            self.root.destroy()
            return

        # Τίτλος
        label = tk.Label(root, text="📺 Επιλέξτε Κανάλι:", font=("Arial", 14, "bold"))
        label.pack(pady=10)

        # Λίστα με scrollbar
        frame = tk.Frame(root)
        frame.pack(pady=10, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(frame, orient=tk.VERTICAL)
        self.listbox = tk.Listbox(frame, yscrollcommand=scrollbar.set, font=("Arial", 11))
        scrollbar.config(command=self.listbox.yview)
        
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Προσθήκη καναλιών στη λίστα
        for ch in self.channels:
            self.listbox.insert(tk.END, ch['name'])

        # Κουμπί για αναπαραγωγή
        play_btn = tk.Button(root, text="▶️ Άνοιγμα στο VLC", font=("Arial", 12, "bold"), 
                             bg="#4CAF50", fg="white", command=self.play_channel)
        play_btn.pack(pady=20, fill=tk.X, padx=20)

    def load_channels(self):
        url = "https://iptv-org.github.io/iptv/countries/gr.m3u"
        try:
            response = requests.get(url, timeout=10)
            lines = response.text.split('\n')
            channels = []
            current_name = ""
            for line in lines:
                if line.startswith("#EXTINF"):
                    if "," in line:
                        current_name = line.split(",")[-1].strip()
                elif line.startswith("http"):
                    if current_name and ".m3u8" in line:
                        channels.append({"name": current_name, "url": line.strip()})
                        current_name = ""
            return channels
        except Exception as e:
            print(f"Σφάλμα: {e}")
            return []

    def play_channel(self):
        try:
            selected_index = self.listbox.curselection()[0]
            channel_url = self.channels[selected_index]['url']
            channel_name = self.channels[selected_index]['name']
            
            print(f"🚀 Άνοιγμα του καναλιού {channel_name} στο VLC...")
            
            # Διαδρομή για το κλασικό VLC στα Windows
            vlc_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
            
            if os.path.exists(vlc_path):
                # Ανοίγει το VLC και του δίνει απευθείας το link του καναλιού
                subprocess.Popen([vlc_path, channel_url])
            else:
                messagebox.showerror("VLC Not Found", "Δεν βρέθηκε το VLC Media Player στο PC σου.\nΣιγουρέψου ότι το έχεις εγκαταστήσει στο C:\\Program Files\\VideoLAN\\VLC\\")
                
        except IndexError:
            messagebox.showwarning("Προσοχή", "Παρακαλώ επιλέξτε ένα κανάλι από τη λίστα πρώτα!")

if __name__ == "__main__":
    root = tk.Tk()
    app = TVApp(root)
    root.mainloop()
