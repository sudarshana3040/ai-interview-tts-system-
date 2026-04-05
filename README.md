# 🎤 AI Interview Text-to-Speech System

A Python-based Text-to-Speech (TTS) module designed for an AI-powered interview monitoring system.
This project converts AI-generated interview questions into natural and real-time voice output.

---

## 🚀 Features

* 🔊 Convert text to speech instantly
* ⚡ Real-time voice using offline TTS
* 🎧 Natural voice using Google TTS
* 🌍 Multilingual support (English, Hindi, Kannada, etc.)
* 🧠 Easy integration with AI-generated questions
* 📁 Audio caching for performance optimization
* 🖥 Works on Windows, Linux, and Mac

---

## 🧰 Technologies Used

* Python
* gTTS
* pyttsx3
* playsound

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/ai-interview-tts-system.git
cd ai-interview-tts-system
```

2. Install dependencies:

```bash
pip install gtts playsound==1.2.2 pyttsx3
```

---

## ▶️ Usage

Run the program:

```bash
python tts_interview_system.py
```

---

## 🧠 How It Works

1. AI generates interview questions
2. The system converts text → speech
3. Audio is played to the candidate
4. Supports both:

   * ⚡ Fast (real-time speech)
   * 🎧 Natural (high-quality voice)

---

## 🧪 Example

```python
from tts_interview_system import InterviewTTS

tts = InterviewTTS()

tts.speak("Tell me about yourself", mode="fast")
tts.speak("Welcome to the interview", mode="natural")
```

---

## 🌍 Supported Languages

| Language | Code |
| -------- | ---- |
| English  | en   |
| Hindi    | hi   |
| Kannada  | kn   |
| French   | fr   |

---

## 📁 Project Structure

```
ai-interview-tts-system/
│── tts_interview_system.py
│── audio_cache/
```

---

## ⚠️ Limitations

* gTTS requires internet connection
* pyttsx3 voice quality is basic
* No speech recognition (input not included)

---

## 🔮 Future Improvements

* 🎤 Speech-to-Text (candidate answers)
* 🧠 AI-based answer evaluation
* 🌐 Web-based interface
* 📊 Interview analytics dashboard

---

## 🤝 Contributing

Feel free to fork this repository and contribute!

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

Developed for AI Interview Monitoring System Project
