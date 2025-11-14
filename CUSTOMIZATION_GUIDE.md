# 🎨 SmartAttend Customization Guide

Make SmartAttend truly yours with these customization options!

## 🏷️ Branding Customization

### 1. Change Application Name

**Desktop App (attendance.py):**
```python
# Line ~60
titl = tk.Label(
    window, text="YourAppName", 
    bg="#0f172a", 
    fg="#3b82f6", 
    font=("Verdana", 27, "bold"),
)

# Line ~65
a = tk.Label(
    window,
    text="Your Custom Tagline",
    bg="#0f172a",
    fg="#60a5fa",
    bd=10,
    font=("Verdana", 35, "bold"),
)
```

**Frontend (frontend/app/page.tsx):**
```typescript
// Line ~15
<div className="text-2xl font-bold">
  YourAppName
</div>
```

**Backend (backend/app.py):**
```python
# Line ~150
return jsonify({
    "app_name": "YourAppName",
    "version": "2.0",
    "description": "Your custom description",
})
```

### 2. Change Logo/Icon

**Desktop App:**
```python
# attendance.py - Line ~50
logo = Image.open("UI_Image/your_logo.png")
logo = logo.resize((50, 47), Image.LANCZOS)
```

**Frontend:**
```typescript
// frontend/app/page.tsx - Line ~12
<div className="w-10 h-10 bg-gradient-to-br from-blue-500 to-indigo-600">
  <span className="text-white font-bold text-lg">Y</span>
  {/* Or use an image */}
  <img src="/your-logo.png" alt="Logo" />
</div>
```

## 🎨 Color Theme Customization

### Desktop Application Colors

**Edit config.py:**
```python
THEME = {
    "bg_primary": "#your_color",      # Main background
    "bg_secondary": "#your_color",    # Secondary background
    "text_primary": "#your_color",    # Main text
    "text_secondary": "#your_color",  # Secondary text
    "accent_blue": "#your_color",     # Blue accent
    "accent_green": "#your_color",    # Green accent
    "accent_purple": "#your_color",   # Purple accent
    "accent_red": "#your_color",      # Red accent
}
```

**Apply in attendance.py:**
```python
from config import THEME

window.configure(background=THEME["bg_primary"])

button = tk.Button(
    window,
    bg=THEME["accent_blue"],
    fg=THEME["text_primary"],
    # ...
)
```

### Web Application Colors

**Frontend (frontend/app/globals.css):**
```css
:root {
  --primary: #your_color;
  --secondary: #your_color;
  --accent: #your_color;
  --background: #your_color;
  --foreground: #your_color;
}
```

**Or use Tailwind config (frontend/tailwind.config.js):**
```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: '#your_color',
        secondary: '#your_color',
        accent: '#your_color',
      }
    }
  }
}
```

## 🖼️ UI Customization

### Button Styles

**Desktop App:**
```python
# attendance.py
custom_button = tk.Button(
    window,
    text="Your Button",
    bg="#your_bg_color",
    fg="#your_text_color",
    font=("YourFont", 16, "bold"),
    bd=10,
    relief=RIDGE,  # or FLAT, SUNKEN, RAISED, GROOVE
    cursor="hand2",
    activebackground="#hover_color",
)
```

### Window Size

**Desktop App:**
```python
# attendance.py - Line ~40
window.geometry("1920x1080")  # Your preferred size
```

### Font Customization

```python
# attendance.py
CUSTOM_FONT = ("Arial", 16, "bold")  # Font family, size, style

label = tk.Label(
    window,
    text="Text",
    font=CUSTOM_FONT,
)
```

## ⚙️ Feature Customization

### 1. Image Capture Settings

**config.py:**
```python
IMAGE_CAPTURE_COUNT = 100  # Increase for better accuracy
CAMERA_WIDTH = 1920        # Higher resolution
CAMERA_HEIGHT = 1080
CAMERA_INDEX = 0           # Change if you have multiple cameras
```

### 2. Recognition Threshold

**config.py:**
```python
FACE_RECOGNITION_THRESHOLD = 60  # Lower = stricter (default: 70)
DEEPFACE_THRESHOLD = 0.5         # Lower = stricter (default: 0.6)
```

### 3. Attendance Duration

**config.py:**
```python
ATTENDANCE_DURATION = 30  # Seconds (default: 20)
```

### 4. Text-to-Speech

**config.py:**
```python
TTS_ENABLED = False  # Disable TTS
TTS_RATE = 200       # Faster speech
```

**Or customize voice:**
```python
# attendance.py
def text_to_speech(user_text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # Change voice
    engine.setProperty('rate', 150)            # Speed
    engine.setProperty('volume', 0.9)          # Volume
    engine.say(user_text)
    engine.runAndWait()
```

## 📊 Data Customization

### 1. Student Fields

**Add custom fields to CSV:**
```python
# takeImage.py
with open(csv_path, 'w', newline='') as csvFile:
    writer = csv.writer(csvFile)
    writer.writerow([
        'Enrollment', 
        'Name', 
        'Email',           # New field
        'Department',      # New field
        'Registration_Date'
    ])
```

### 2. Attendance Fields

**automaticAttedance.py:**
```python
col_names = [
    "Enrollment", 
    "Name", 
    "Time",        # Add timestamp
    "Confidence"   # Add confidence score
]
```

## 🎯 Advanced Customization

### 1. Add New Face Recognition Model

**backend/app.py:**
```python
# Add to ModelManager class
def _initialize_models(self):
    # ... existing code ...
    
    # Add your custom model
    from your_model import YourModel
    self.custom_model = YourModel()
    logger.info("✅ Custom model loaded")
```

### 2. Add Email Notifications

**Create email_utils.py:**
```python
import smtplib
from email.mime.text import MIMEText

def send_attendance_email(student_email, subject, attendance_data):
    msg = MIMEText(attendance_data)
    msg['Subject'] = subject
    msg['From'] = 'your-email@example.com'
    msg['To'] = student_email
    
    with smtplib.SMTP('smtp.gmail.com', 587) as server:
        server.starttls()
        server.login('your-email@example.com', 'your-password')
        server.send_message(msg)
```

### 3. Add SMS Notifications

**Using Twilio:**
```python
from twilio.rest import Client

def send_sms(phone_number, message):
    client = Client('account_sid', 'auth_token')
    message = client.messages.create(
        body=message,
        from_='+1234567890',
        to=phone_number
    )
```

### 4. Add Biometric Integration

**Fingerprint scanner:**
```python
# Add to registration process
def register_with_fingerprint(enrollment, name):
    # Capture face
    capture_face_images(enrollment, name)
    
    # Capture fingerprint
    fingerprint_data = capture_fingerprint()
    save_fingerprint(enrollment, fingerprint_data)
```

### 5. Add QR Code Generation

```python
import qrcode

def generate_student_qr(enrollment, name):
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(f"Student: {name}\nID: {enrollment}")
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(f"QRCodes/{enrollment}.png")
```

## 🌐 Localization

### Add Multiple Languages

**Create translations.py:**
```python
TRANSLATIONS = {
    'en': {
        'welcome': 'Welcome to SmartAttend',
        'register': 'Register Student',
        'attendance': 'Mark Attendance',
    },
    'es': {
        'welcome': 'Bienvenido a SmartAttend',
        'register': 'Registrar Estudiante',
        'attendance': 'Marcar Asistencia',
    },
    'fr': {
        'welcome': 'Bienvenue à SmartAttend',
        'register': 'Inscrire un Étudiant',
        'attendance': 'Marquer la Présence',
    }
}

def get_text(key, lang='en'):
    return TRANSLATIONS.get(lang, {}).get(key, key)
```

**Use in application:**
```python
from translations import get_text

current_lang = 'en'  # or 'es', 'fr'

label = tk.Label(
    window,
    text=get_text('welcome', current_lang),
)
```

## 📱 Mobile App Integration

### Add REST API Endpoints

**backend/app.py:**
```python
@app.route('/api/mobile/register', methods=['POST'])
def mobile_register():
    data = request.json
    enrollment = data.get('enrollment')
    name = data.get('name')
    image_data = data.get('image')  # Base64 encoded
    
    # Process registration
    # ...
    
    return jsonify({'success': True})

@app.route('/api/mobile/attendance', methods=['POST'])
def mobile_attendance():
    data = request.json
    image_data = data.get('image')
    subject = data.get('subject')
    
    # Process attendance
    # ...
    
    return jsonify({'success': True, 'student': name})
```

## 🎨 Custom Themes

### Create Theme Presets

**themes.py:**
```python
THEMES = {
    'blue': {
        'bg_primary': '#0f172a',
        'accent': '#3b82f6',
    },
    'green': {
        'bg_primary': '#064e3b',
        'accent': '#10b981',
    },
    'purple': {
        'bg_primary': '#1e1b4b',
        'accent': '#8b5cf6',
    },
    'dark': {
        'bg_primary': '#000000',
        'accent': '#ffffff',
    }
}

def apply_theme(theme_name):
    return THEMES.get(theme_name, THEMES['blue'])
```

## 🔧 Configuration File

### Create User Config

**user_config.json:**
```json
{
  "app_name": "YourAppName",
  "theme": "blue",
  "language": "en",
  "camera_index": 0,
  "image_count": 60,
  "threshold": 70,
  "tts_enabled": true,
  "auto_backup": true,
  "email_notifications": false
}
```

**Load in application:**
```python
import json

def load_config():
    with open('user_config.json', 'r') as f:
        return json.load(f)

config = load_config()
APP_NAME = config['app_name']
THEME = config['theme']
```

## 📝 Custom Reports

### Add PDF Export

```python
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_pdf_report(subject, attendance_data):
    pdf = canvas.Canvas(f"reports/{subject}_report.pdf", pagesize=letter)
    pdf.setTitle(f"{subject} Attendance Report")
    
    # Add content
    pdf.drawString(100, 750, f"Attendance Report - {subject}")
    # ... add more content
    
    pdf.save()
```

## 🎯 Tips for Customization

1. **Always backup** before making changes
2. **Test thoroughly** after each change
3. **Keep documentation** updated
4. **Use version control** (git)
5. **Comment your code** for future reference
6. **Follow naming conventions**
7. **Keep it simple** - don't over-complicate

## 📚 Resources

- [Tkinter Documentation](https://docs.python.org/3/library/tkinter.html)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [OpenCV Documentation](https://docs.opencv.org/)
- [Tailwind CSS](https://tailwindcss.com/docs)

---

**Make SmartAttend Your Own!** 🎨

Need help? Open an issue on GitHub!
