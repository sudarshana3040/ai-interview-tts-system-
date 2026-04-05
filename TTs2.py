import os
import hashlib
from gtts import gTTS
from playsound import playsound
import pyttsx3


class InterviewTTS:
    def __init__(self, cache_dir="audio_cache"):
        self.cache_dir = cache_dir

        # Create cache directory
        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir)

        # Initialize offline engine (for live speech)
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 170)   # Speed
        self.engine.setProperty('volume', 1.0) # Volume

    # -------------------- UTIL -------------------- #
    def _generate_filename(self, text, lang):
        unique_string = text + lang
        file_hash = hashlib.md5(unique_string.encode()).hexdigest()
        return os.path.join(self.cache_dir, f"{file_hash}.mp3")

    def clean_text(self, text):
        return text.replace("\n", " ").strip()

    # -------------------- gTTS (Natural Voice) -------------------- #
    def generate_audio(self, text, lang='en'):
        text = self.clean_text(text)
        file_path = self._generate_filename(text, lang)

        if os.path.exists(file_path):
            return file_path

        try:
            tts = gTTS(text=text, lang=lang, slow=False)
            tts.save(file_path)
            return file_path
        except Exception as e:
            print("gTTS Error:", e)
            return None

    def play_audio(self, file_path):
        try:
            playsound(file_path)
        except Exception as e:
            print("Playback Error:", e)

    def speak_natural(self, text, lang='en'):
        file_path = self.generate_audio(text, lang)
        if file_path:
            self.play_audio(file_path)

    # -------------------- pyttsx3 (Instant Voice) -------------------- #
    def speak_fast(self, text):
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print("pyttsx3 Error:", e)

    # -------------------- SMART SPEAK -------------------- #
    def speak(self, text, lang='en', mode="fast"):
        """
        mode = "fast"  → instant (pyttsx3)
        mode = "natural" → better voice (gTTS)
        """
        if mode == "natural":
            self.speak_natural(text, lang)
        else:
            self.speak_fast(text)


# -------------------- INTERVIEW SYSTEM DEMO -------------------- #

def interview_demo():
    tts = InterviewTTS()

    print("Interview System Started...\n")

    # Start message (instant)
    tts.speak("I got, I got, I got, I got Loyalty, got royalty inside my DNA Quarter piece, got war, and peace inside my DNA I got power, poison, pain, and joy inside my DNA I got hustle, though, ambition flow inside my DNA I was born like this Since one like this, immaculate conception I transform like this, perform like this", mode="fast")

    # AI Question 1 (natural voice)
    q1 = "Tell me about yourself"
    print("Q1:", q1)
    tts.speak(q1, mode="natural")

    # AI Question 2 (fast)
    q2 = "What are your strengths?"
    print("Q2:", q2)
    tts.speak(q2, mode="slow")

    # Multilingual example
    tts.speak("आपका इंटरव्यू शुरू हो चुका है", lang='hi', mode="natural")

    # Alert
    tts.speak("Time is up. Please stop answering.", mode="fast")


# -------------------- AI INTEGRATION EXAMPLE -------------------- #

def speak_ai_question(question_text):
    tts = InterviewTTS()
    tts.speak(question_text, mode="fast")


# -------------------- MAIN -------------------- #

if __name__ == "__main__":
    interview_demo()