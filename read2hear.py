import cv2
import pytesseract
from gtts import gTTS
from langdetect import detect
from playsound import playsound
import speech_recognition as sr
import threading
import uuid
import os
import sys
import time

# --------------------------------------------------
# TESSERACT PATH
# --------------------------------------------------
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Users\YASH BORSE\Downloads\Read2Hear\Tesseract-OCR\tesseract.exe"
)

# --------------------------------------------------
# SPEAK SYSTEM MESSAGE
# --------------------------------------------------
def speak_message(text, lang="en"):
    try:
        tts = gTTS(text=text, lang=lang, slow=False)
        f = f"sys_{uuid.uuid4()}.mp3"
        tts.save(f)
        playsound(f)
        os.remove(f)
    except:
        pass

# --------------------------------------------------
# SPEAK OCR TEXT
# --------------------------------------------------
def speak_text(text):
    try:
        lang = detect(text)
    except:
        lang = "en"

    print("\n📖 Extracted Text:\n", text)

    try:
        tts = gTTS(text=text, lang=lang, slow=False)
        f = f"tts_{uuid.uuid4()}.mp3"
        tts.save(f)
        playsound(f)
        os.remove(f)
    except:
        pass

# --------------------------------------------------
# OCR PIPELINE
# --------------------------------------------------
def capture_and_read(frame):
    img = f"img_{uuid.uuid4()}.jpg"
    cv2.imwrite(img, frame)
    text = pytesseract.image_to_string(img, lang="eng+hin+mar")
    os.remove(img)
    speak_text(text)

# --------------------------------------------------
# VOICE COMMAND (LAPTOP MIC ONLY)
# --------------------------------------------------
voice_cmd = None
listening = True

def listen_voice():
    global voice_cmd, listening
    r = sr.Recognizer()
    mic = sr.Microphone()  # laptop microphone

    with mic as src:
        r.adjust_for_ambient_noise(src)

    while listening:
        try:
            with mic as src:
                audio = r.listen(src, timeout=5, phrase_time_limit=4)

            cmd = r.recognize_google(audio, language="en-IN").lower()

            if "capture" in cmd:
                voice_cmd = "capture"
            elif "exit" in cmd or "stop" in cmd:
                voice_cmd = "exit"
        except:
            continue

# --------------------------------------------------
# 🔒 EXTERNAL CAMERA DETECTION ONLY
# --------------------------------------------------
def get_external_camera_index():
    print("🔍 Searching for EXTERNAL webcam...")
    for i in range(1, 10):  # start from 1 → skip internal camera
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print(f"✅ External webcam detected at index {i}")
                cap.release()
                return i
        cap.release()

    return None

# --------------------------------------------------
# MAIN
# --------------------------------------------------
def main():
    global voice_cmd, listening

    cam_index = get_external_camera_index()
    if cam_index is None:
        print("❌ External webcam NOT detected")
        speak_message("External webcam not detected. Please connect webcam.")
        sys.exit(1)

    cap = cv2.VideoCapture(cam_index, cv2.CAP_DSHOW)

    if not cap.isOpened():
        speak_message("Failed to open external webcam")
        sys.exit(1)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    cap.set(cv2.CAP_PROP_FPS, 30)

    speak_message("External webcam ready. Say capture or press Z.")
    print("🎥 USING EXTERNAL WEBCAM ONLY")

    threading.Thread(target=listen_voice, daemon=True).start()
    last_action = time.time()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Read2Hear - External Webcam Only", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('z') or voice_cmd == "capture":
            speak_message("Capturing image")
            capture_and_read(frame)
            voice_cmd = None
            last_action = time.time()

        elif key == ord('x') or voice_cmd == "exit":
            speak_message("Exiting program")
            break

        if time.time() - last_action > 12:
            speak_message("Please say capture")
            last_action = time.time()

    listening = False
    cap.release()
    cv2.destroyAllWindows()

# --------------------------------------------------
if __name__ == "__main__":
    main()
