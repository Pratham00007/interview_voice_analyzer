# 🧠 Interview AI – Voice & Communication Analyzer

![Banner](https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExbzZzN2hkaWNnNHVjMHlmcnc2cnkwNXN5b2IzYjVpZTdteXlxYmdyeSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/TgP6vdMSAknVWzoC05/giphy.gif)

**Your personal AI interviewer that evaluates speech, vocal confidence, and communication skills!**

---

## 🚀 Overview

Interview AI is an **all-in-one Python tool** that analyzes your speech performance in interviews.
It uses **Whisper** for transcription and filler-word analysis, and **openSMILE** for acoustic features like **pitch, jitter, shimmer, energy, and HNR**.

The tool provides:

* **Transcript & WPM**
* **Filler word count**
* **Acoustic metrics**
* **Overall confidence score (0–100)**
* **Suggestions to improve your speech**
* **Visual charts for easy interpretation**

Perfect for **job interview prep, public speaking practice, or communication coaching**.

---

## 🎯 Features

| Feature                    | Description                                                |
| -------------------------- | ---------------------------------------------------------- |
| **Transcript**             | Automatic transcription of your audio using OpenAI Whisper |
| **Filler Words**           | Counts “um”, “uh”, “so”, “like” and other filler words     |
| **Words per Minute (WPM)** | Calculates your speaking rate                              |
| **Pitch & Variation**      | Measures vocal pitch mean and variation                    |
| **Jitter & Shimmer**       | Detects voice stability                                    |
| **Energy & HNR**           | Monitors volume and voice quality                          |
| **Score & Suggestions**    | Generates an overall score and actionable tips             |
| **Visual Charts**          | Bar and pie charts for easy understanding                  |

---

## 🛠 Installation

1. Clone the repository:

```bash
git clone https://github.com/Pratham00007/interview_voice_analyzer.git
cd interview_voice_analyzer
```

2. Install Python dependencies:

```bash
pip install openai-whisper pandas matplotlib numpy
```

3. Ensure **FFmpeg** is installed and accessible in your PATH.

4. Download **openSMILE** and set paths in the script:

```python
OPENSMILE_EXE = "path/to/SMILExtract.exe"
OPENSMILE_CONFIG = "path/to/GeMAPSv01a.conf"
```

---

## 🎤 Usage

Run the analysis on your audio file (WAV format):

```bash
python interview_ai_report.py answer.wav
```

✅ The tool will output:

* Transcript
* Filler word count
* WPM
* Pitch, jitter, shimmer, energy, HNR
* Overall score & suggestions
* Bar & pie chart visualizations

![Example Report](https://media.giphy.com/media/26gssIytJvy1b1THO/giphy.gif)

---

## 📊 Output Example

```
📝 Transcript:
Hello, my name is Pratek Shred. I am currently pursuing BTEC in CCI...

📊 Speech Metrics
Duration: 30.5 sec
Words per minute: 90
Filler words: 2

🎤 Acoustic Metrics
Pitch Mean: 120 Hz
Pitch Variation: 4.2
Jitter: 0.0134
Shimmer: 0.0156
Energy: 70.5
HNR: 22.3

🏆 Overall Score: 85 / 100

💡 Suggestions:
- Reduce filler words.
- Speak slightly faster.
- Excellent performance overall!
```

![Charts Example](https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExMm15cG1idWlmcTBweDZmNGFsaGxwcG41MWVpZHQweTJzMndhZHQydiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/5PhDdJQd2yG1MvHzJ6/giphy.gif)

---

## 🌟 Why Use Interview AI?

* **Boost confidence**: Understand your vocal habits
* **Identify improvement areas**: Filler words, vocal stability, speech rate
* **Visual & intuitive**: Easy-to-read charts and suggestions
* **Open-source & customizable**: Add your own scoring rules or features

---

## 🛠 How It Works

1. **Whisper** transcribes your speech and counts filler words.
2. **openSMILE** analyzes your voice for acoustic features.
3. **Python engine** calculates scores and generates visual graphs.
4. **Suggestions** are provided based on thresholds for WPM, jitter, shimmer, and pitch variation.

---

## 💡 Future Enhancements

* Export **PDF/HTML reports**
* Add **AI-generated feedback** (using GPT)
* Web app interface with **Streamlit**
* Multi-language support

---

## 📁 Folder Structure

```
interview-ai/
├── interview_ai_report.py  # Main script
├── README.md               # This file
├── features.csv            # Temporary output
└── sample_audio.wav        # Example audio
```

---

## ⚡ Tips

* Use **clear audio** for best results
* Avoid background noise
* Keep speech **natural**
* Record at **16kHz mono** (recommended)

---

## 🤝 Contributions

Contributions are welcome! Feel free to:

* Add **new features**
* Improve **scoring algorithms**
* Enhance **visualizations**

---

## 📝 License

MIT License – free for personal & commercial use.
