import os
from flask import Flask, render_template_string, send_from_directory

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOWNLOAD_FOLDER = os.path.join(BASE_DIR, 'files')
app.config['DOWNLOAD_FOLDER'] = DOWNLOAD_FOLDER

# ΠΡΟΓΡΑΜΜΑΤΙΣΜΕΝΗ ΒΑΣΗ ΔΕΔΟΜΕΝΩΝ ΓΙΑ ΤΑ SCRIPTS (Λεπτομέρειες & Βιβλιοθήκες)
# Μπορείς να προσθέσεις ή να αλλάξεις τις βιβλιοθήκες εδώ!
SCRIPT_DATA = {
    "austonaut game.py": {"info": "Ένα arcade παιχνίδι με αστροναύτη.", "libs": "pygame"},
    "rock paper scisors with camera.py": {"info": "Πέτρα, ψαλίδι, χαρτί με αναγνώριση κινήσεων μέσω κάμερας.", "libs": "opencv-python, mediapipe"},
    "AUTO CLICKER.py": {"info": "Εργαλείο για αυτόματα κλικ στο σημείο του κέρσορα.", "libs": "pyautogui, pynput"},
    "close pc.py": {"info": "Script που κλείνει αυτόματα τον υπολογιστή.", "libs": "Δεν χρειάζεται εξωτερικές βιβλιοθήκες (χρησιμοποιεί os)"},
    "COPY READER.py": {"info": "Αναγιγνώσκει ή αντιγράφει δεδομένα κειμένου.", "libs": "pyperclip"},
    "Duplicate File Finder.py": {"info": "Σαρώνει έναν φάκελο και βρίσκει διπλότυπα αρχεία για εξοικονόμηση χώρου.", "libs": "Δεν χρειάζεται εξωτερικές βιβλιοθήκες"},
    "euro to dollars.py": {"info": "Μετατροπέας νομισμάτων σε πραγματικό χρόνο.", "libs": "requests (αν τραβάει ισοτιμίες) ή καμία"},
    "MORS CODE.py": {"info": "Μεταφράζει κείμενο σε κώδικα Μορς και το αντίστροφο.", "libs": "Δεν χρειάζεται εξωτερικές βιβλιοθήκες"},
    "password manager": {"info": "Ασφαλής αποθήκευση και διαχείριση κωδικών πρόσβασης.", "libs": "cryptography"},
    "QR CODE MAKER.py": {"info": "Δημιουργεί κώδικες QR από links ή κείμενα.", "libs": "qrcode, pillow"},
    "screen recorder": {"info": "Καταγράφει την οθόνη του υπολογιστή σε αρχείο βίντεο.", "libs": "opencv-python, pyautogui, numpy"},
    "speech to writting.py": {"info": "Μετατρέπει τη φωνή σας (ομιλία) σε γραπτό κείμενο.", "libs": "SpeechRecognition, pyaudio"},
    "tv all over the world.py": {"info": "Script για αναπαραγωγή live καναλιών τηλεόρασης μέσω IPTV.", "libs": "requests, vlc (ή παρόμοιο player)"},
    "youtube downloader.py": {"info": "Λήψη βίντεο ή ήχου απευθείας από το YouTube.", "libs": "pytube ή yt-dlp"},
    "μαθημα python για αρχαριους.word.py": {"info": "Εκπαιδευτικό script με βασικά μαθήματα Python.", "libs": "Δεν χρειάζεται εξωτερικές βιβλιοθήκες"}
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="el">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Python Scripts & AI Assistant</title>
    <style>
        :root {
            --bg-main: #0b0f19;
            --bg-container: #151f32;
            --bg-card: #1d2b44;
            --accent: #0ea5e9;
            --accent-hover: #0284c7;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --border: #2e3f5b;
        }

        body { 
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; 
            margin: 0; 
            padding: 40px 20px; 
            background-color: var(--bg-main); 
            color: var(--text-main);
            -webkit-font-smoothing: antialiased;
        }

        .container {
            max-width: 900px;
            margin: 0 auto;
            background: var(--bg-container);
            padding: 40px;
            border-radius: 16px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4);
        }

        h1 { 
            color: var(--text-main); 
            border-bottom: 1px solid var(--border);
            padding-bottom: 20px;
            margin-top: 0;
            font-size: 2.2rem;
            font-weight: 600;
        }

        h2 {
            color: var(--text-main);
            margin-top: 50px;
            border-bottom: 1px solid var(--border);
            padding-bottom: 12px;
            font-size: 1.5rem;
            font-weight: 500;
        }

        .subtitle {
            color: var(--text-muted);
            font-size: 1.1rem;
            margin-top: -10px;
            margin-bottom: 30px;
        }

        ul { list-style-type: none; padding: 0; margin: 0; }

        li { 
            background: var(--bg-card); 
            margin: 12px 0; 
            padding: 16px 24px; 
            border-radius: 8px; 
            display: flex;
            justify-content: space-between;
            align-items: center;
            border: 1px solid var(--border);
            transition: all 0.2s ease-in-out;
        }

        li:hover {
            border-color: var(--accent);
            background: #233350;
        }

        .filename { 
            font-weight: 500; 
            color: #f1f5f9; 
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .download-btn { 
            background-color: var(--accent);
            color: white; 
            text-decoration: none; 
            font-weight: 600; 
            padding: 10px 20px;
            border-radius: 6px;
            transition: background 0.2s;
            font-size: 0.95rem;
        }

        .download-btn:hover { 
            background-color: var(--accent-hover);
        }

        .empty { 
            color: var(--text-muted); 
            text-align: center; 
            font-style: italic; 
            padding: 30px;
            border: 1px dashed var(--border);
            border-radius: 8px;
        }
        
        /* ASSISTANT CHAT STYLE */
        .chat-container {
            background: var(--bg-card);
            border-radius: 12px;
            border: 1px solid var(--border);
            padding: 24px;
            margin-top: 20px;
        }

        .chat-box {
            height: 300px;
            overflow-y: auto;
            border: 1px solid var(--border);
            background: var(--bg-main);
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 16px;
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .msg {
            max-width: 80%;
            padding: 12px 16px;
            border-radius: 8px;
            font-size: 0.95rem;
            line-height: 1.5;
        }

        .msg.user {
            background: var(--accent);
            color: white;
            align-self: flex-end;
        }

        .msg.ai {
            background: #24344f;
            color: #f1f5f9;
            align-self: flex-start;
            border-left: 3px solid var(--accent);
        }

        .chat-input-area {
            display: flex;
            gap: 12px;
        }

        .chat-input {
            flex: 1;
            background: var(--bg-main);
            border: 1px solid var(--border);
            padding: 14px;
            border-radius: 6px;
            color: white;
            font-size: 1rem;
            outline: none;
            transition: border-color 0.2s;
        }

        .chat-input:focus { border-color: var(--accent); }

        .send-btn {
            background: var(--accent);
            color: white;
            border: none;
            padding: 0 24px;
            border-radius: 6px;
            font-weight: 600;
            cursor: pointer;
            font-size: 1rem;
            transition: background 0.2s;
        }

        .send-btn:hover { background-color: var(--accent-hover); }

        /* FAQ Section */
        .faq-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
            margin-top: 25px;
        }

        .faq-box {
            background: var(--bg-card);
            padding: 20px;
            border-radius: 8px;
            border: 1px solid var(--border);
        }

        .question { font-weight: 600; color: var(--accent); margin-bottom: 8px; }
        .answer { color: #cbd5e1; line-height: 1.5; font-size: 0.95rem; }
        code { background: var(--bg-main); padding: 3px 6px; border-radius: 4px; color: #f43f5e; font-family: monospace; font-size: 0.9rem; }
    </style>
</head>
<body>

    <div class="container">
        <h1>Python Scripts Repository</h1>
        <p class="subtitle">Κατάλογος διαθέσιμων σεναρίων κώδικα προς λήψη. Επιλέξτε το αρχείο που σας ενδιαφέρει:</p>

        <ul>
        {% for file in files %}
            <li>
                <span class="filename" data-name="{{ file }}">
                    {% if 'game' in file or 'scisors' in file %}🎮
                    {% elif 'clicker' in file or 'pc' in file %}⚙️
                    {% elif 'password' in file or 'finder' in file %}🔒
                    {% elif 'recorder' in file or 'downloader' in file or 'tv' in file %}🎥
                    {% elif 'code' in file or 'reader' in file %}💻
                    {% else %}📄{% endif %}
                    {{ file }}
                </span>
                <a class="download-btn" href="{{ url_for('download_file', filename=file) }}">Download</a>
            </li>
        {% else %}
            <li class="empty">Δεν βρέθηκαν διαθέσιμα αρχεία στον κατάλογο 'files'.</li>
        {% endfor %}
        </ul>

        <h2>🤖 Αυτοματοποιημένος Βοηθός AI</h2>
        <p style="color: var(--text-muted); margin-top: -15px; margin-bottom: 20px;">Ρωτήστε το σύστημα για τις απαιτούμενες βιβλιοθήκες ή τη λειτουργία οποιουδήποτε script της λίστας.</p>
        
        <div class="chat-container">
            <div class="chat-box" id="chatBox">
                <div class="msg ai">Γεια σας. Είμαι ο ψηφιακός βοηθός του αποθετηρίου. Μπορείτε να με ρωτήσετε ποιες βιβλιοθήκες χρειάζεται κάποιο συγκεκριμένο παιχνίδι ή script για να εκτελεστεί σωστά.</div>
            </div>
            <div class="chat-input-area">
                <input type="text" id="userInput" class="chat-input" placeholder="π.χ. Ποιες βιβλιοθήκες θέλει το rock paper scisors;" onkeypress="checkEnter(event)">
                <button class="send-btn" onclick="sendMessage()">Αποστολή</button>
            </div>
        </div>

        <h2>💬 Τεχνική Υποστήριξη (FAQ)</h2>
        <div class="faq-grid">
            <div class="faq-box">
                <div class="question">Πώς γίνεται η εκτέλεση των αρχείων;</div>
                <div class="answer">Μετά τη λήψη, ανοίξτε τη Γραμμή Εντολών (Terminal/CMD) στον φάκελο του αρχείου και εκτελέστε την εντολή <code>python ονομα_αρχειου.py</code>.</div>
            </div>

            <div class="faq-box">
                <div class="question">Τι πρέπει να κάνω σε περίπτωση ModuleNotFoundError;</div>
                <div class="answer">Το σφάλμα αυτό σημαίνει ότι λείπει κάποια βιβλιοθήκη. Χρησιμοποιήστε την εντολή <code>pip install όνομα_βιβλιοθήκης</code> για να την εγκαταστήσετε.</div>
            </div>
        </div>
    </div>

    <script>
        // Εισαγωγή της βάσης δεδομένων από την Python στην JavaScript
        const scriptDatabase = {{ script_info | tojson }};

        function checkEnter(event) {
            if (event.key === 'Enter') { sendMessage(); }
        }

        function sendMessage() {
            let input = document.getElementById('userInput');
            let text = input.value.trim();
            if (text === '') return;

            appendMessage(text, 'user');
            input.value = '';

            setTimeout(() => {
                let reply = processAiResponse(text);
                appendMessage(reply, 'ai');
            }, 350);
        }

        function appendMessage(text, sender) {
            let chatBox = document.getElementById('chatBox');
            let msgDiv = document.createElement('div');
            msgDiv.classList.add('msg', sender);
            msgDiv.innerHTML = text;
            chatBox.appendChild(msgDiv);
            chatBox.scrollTop = chatBox.scrollHeight;
        }

        function processAiResponse(query) {
            let text = query.toLowerCase();
            
            // Έλεγχος αν η ερώτηση αφορά βιβλιοθήκες ή πληροφορίες
            let isLibraryQuery = text.includes('βιβλιοθηκ') || text.includes('library') || text.includes('libraries') || text.includes('pip') || text.includes('θελει') || text.includes('χρειαζεται');
            
            // Αναζήτηση αν ταιριάζει με κάποιο από τα κλειδιά της βάσης δεδομένων
            for (let filename in scriptDatabase) {
                let cleanName = filename.toLowerCase().replace('.py', '');
                // Σπάμε το όνομα σε λέξεις-κλειδιά για καλύτερη αναγνώριση
                let keywords = cleanName.split(/[\s_.]+/);
                
                // Έλεγχος αν ο χρήστης αναφέρει το όνομα του αρχείου ή βασικές λέξεις του
                let matches = keywords.every(kw => kw.length < 3 || text.includes(kw)) || text.includes(cleanName);
                
                if (matches) {
                    let info = scriptDatabase[filename];
                    if (isLibraryQuery) {
                        return `Για το αρχείο <strong>${filename}</strong>, οι απαραίτητες βιβλιοθήκες είναι: <code>${info.libs}</code>.<br><br>Μπορείτε να τις εγκαταστήσετε τρέχοντας: <code>pip install ${info.libs}</code> στο Terminal.`;
                    } else {
                        return `<strong>${filename}</strong>: ${info.info}<br><strong>Απαιτήσεις:</strong> <code>${info.libs}</code>.`;
                    }
                }
            }

            // Γενικές απαντήσεις αν δεν βρεθεί συγκεκριμένο αρχείο
            if (text.includes('γεια') || text.includes('καλημέρα') || text.includes('χαιρετώ')) {
                return "Γεια σας! Πείτε μου για ποιο script από την παραπάνω λίστα θα θέλατε πληροφορίες ή τεχνική υποστήριξη.";
            }
            
            if (isLibraryQuery) {
                return "Για να σας πω ποιες βιβλιοθήκες χρειάζονται, παρακαλώ αναφέρετε το όνομα του συγκεκριμένου script (π.χ. 'τι βιβλιοθήκες θέλει το screen recorder;').";
            }

            return "Δεν κατάφερα να εντοπίσω το συγκεκριμένο script στην ερώτησή σας. Παρακαλώ βεβαιωθείτε ότι γράψατε σωστά το όνομα του αρχείου όπως εμφανίζεται στη λίστα λήψεων.";
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    if not os.path.exists(app.config['DOWNLOAD_FOLDER']):
        os.makedirs(app.config['DOWNLOAD_FOLDER'])
    files = [f for f in os.listdir(app.config['DOWNLOAD_FOLDER']) if os.path.isfile(os.path.join(app.config['DOWNLOAD_FOLDER'], f))]
    
    # Περνάμε και τα αρχεία και τα δεδομένα τους στο template
    return render_template_string(HTML_TEMPLATE, files=files, script_info=SCRIPT_DATA)

@app.route('/download/<path:filename>')
def download_file(filename):
    return send_from_directory(app.config['DOWNLOAD_FOLDER'], filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)
