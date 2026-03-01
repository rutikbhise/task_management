# 🎧 AI Enabled Smart Reader for Visually Challenged People (Read2Hear)

## 📌 Overview
**Read2Hear** is an AI-powered assistive system designed to help visually challenged individuals read printed text easily. The system captures an image using a camera, extracts text using Optical Character Recognition (OCR), automatically detects the language, and converts the text into natural speech output.

The project is designed to be **portable, affordable, and user-friendly**, and it works on both **Laptop and Raspberry Pi platforms**.

---

## 🚀 Key Features

- 📷 Real-time image capture using laptop or external webcam  
- 📄 Automatic document scanning and perspective correction  
- 🔤 Multilingual OCR support (English, Hindi, Marathi)  
- 🌐 Automatic language detection  
- 🔊 Text-to-Speech audio output  
- 🎤 Voice command support ("capture", "exit")  
- 🔄 Manual camera switching (internal/external)  
- 💻 Works offline after setup  
- 🧠 Designed for visually impaired accessibility  

---

## 🏗️ System Architecture

Camera Input → Image Preprocessing → OCR Engine → Language Detection → Text-to-Speech → Audio Output

---

## 🛠️ Technologies Used

### Software
- Python 3.x  
- OpenCV  
- Tesseract OCR  
- pytesseract  
- gTTS  
- langdetect  
- SpeechRecognition  
- playsound  
- NumPy  

### Hardware
- Laptop / Raspberry Pi 4  
- USB Webcam (optional)  
- Microphone  
- Speaker / Headphones  

---

## 📂 Project Structure
Read2Hear/
│
├── smart_reader.py
├── requirements.txt
├── README.md
└── Tesseract-OCR/


---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yashborse5029/read-2-hear.git
cd read-2-hear

2️⃣ Install Python Dependencies
pip install -r requirements.txt

3️⃣ Install Tesseract OCR
Download and extract Tesseract, then update the path in code:
pytesseract.pytesseract.tesseract_cmd = r"YOUR_TESSERACT_PATH\tesseract.exe"

Make sure these language files exist in tessdata:

1. eng.traineddata

2. hin.traineddata

3. mar.traineddata

4. osd.traineddata

▶️ How to Run
python smart_reader.py
