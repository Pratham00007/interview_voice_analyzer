import whisper
import subprocess
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import sys

# ================= SETTINGS =================
OPENSMILE_EXE = "F:/PRGRAMME/opensmile-3.0.2-windows-x86_64/opensmile-3.0.2-windows-x86_64/bin/SMILExtract.exe"
OPENSMILE_CONFIG = "F:/PRGRAMME/opensmile-3.0.2-windows-x86_64/opensmile-3.0.2-windows-x86_64/config/gemaps/v01a/GeMAPSv01a.conf"
OUTPUT_FILE = "features.csv"
# ============================================


# ================= WHISPER ==================
def run_whisper(audio_file):
    print("Transcribing with Whisper...")
    model = whisper.load_model("base")
    result = model.transcribe(audio_file)

    text = result["text"]
    segments = result["segments"]

    fillers = ["um", "uh", "so", "like"]
    filler_count = sum(1 for w in text.lower().split() if w in fillers)

    duration = segments[-1]["end"]
    words = len(text.split())
    wpm = words / (duration / 60)

    return text, filler_count, wpm, duration
# ============================================


# ================= openSMILE =================
def run_opensmile(audio_file):
    print("🎤 Extracting acoustic features...")
    subprocess.run([
        OPENSMILE_EXE,
        "-C", OPENSMILE_CONFIG,
        "-I", audio_file,
        "-csvoutput", OUTPUT_FILE
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def extract_features():
    df = pd.read_csv(OUTPUT_FILE, sep=";")
    cols = df.columns

    pitch_mean_col = next(c for c in cols if "F0" in c and "mean" in c.lower())
    pitch_std_col = next(c for c in cols if "F0" in c and "std" in c.lower())
    jitter_col = next(c for c in cols if "jitter" in c.lower())
    shimmer_col = next(c for c in cols if "shimmer" in c.lower())
    energy_col = next(c for c in cols if "loudness" in c.lower())
    hnr_col = next(c for c in cols if "hnr" in c.lower())

    features = {
        "pitch_mean": float(df[pitch_mean_col][0]),
        "pitch_std": float(df[pitch_std_col][0]),
        "jitter": float(df[jitter_col][0]),
        "shimmer": float(df[shimmer_col][0]),
        "energy": float(df[energy_col][0]),
        "hnr": float(df[hnr_col][0]),
    }

    return features
# ============================================


# ================= SCORING ==================
def generate_scores(filler_count, wpm, features):
    score = 100

    if filler_count > 5:
        score -= 10
    if wpm < 100:
        score -= 10
    if wpm > 170:
        score -= 5
    if features["jitter"] > 0.02:
        score -= 15
    if features["shimmer"] > 0.35:
        score -= 10
    if features["pitch_std"] < 2:
        score -= 10

    return max(0, min(score, 100))
# ============================================


# ================= GRAPH ====================
def generate_graph(features, wpm, filler_count, score):
    labels = ["Pitch Var", "Jitter", "Shimmer", "Energy", "HNR"]
    values = [
        features["pitch_std"],
        features["jitter"],
        features["shimmer"],
        features["energy"],
        features["hnr"]
    ]

    plt.figure(figsize=(10,5))
    plt.bar(labels, values)
    plt.title("Voice Feature Overview")
    plt.show()

    plt.figure(figsize=(6,6))
    plt.pie([score, 100-score], labels=["Score","Lost"], autopct='%1.1f%%')
    plt.title("Overall Interview Score")
    plt.show()
# ============================================


# ================= REPORT ===================
def print_report(text, filler_count, wpm, duration, features, score):
    print("\n" + "="*60)
    print(" INTERVIEW PERFORMANCE REPORT")
    print("="*60)

    print("\nTranscript:\n")
    print(text)

    print("\nSpeech Metrics")
    print("-"*30)
    print(f"Duration: {duration:.2f} sec")
    print(f"Words per minute: {wpm:.2f}")
    print(f"Filler words: {filler_count}")

    print("\nAcoustic Metrics")
    print("-"*30)
    print(f"Pitch Mean: {features['pitch_mean']:.2f}")
    print(f"Pitch Variation: {features['pitch_std']:.2f}")
    print(f"Jitter: {features['jitter']:.4f}")
    print(f"Shimmer: {features['shimmer']:.4f}")
    print(f"Energy: {features['energy']:.2f}")
    print(f"HNR: {features['hnr']:.2f}")

    print("\n🏆 Overall Score:", score, "/100")

    print("\n💡 Suggestions:")
    if filler_count > 5:
        print("- Reduce filler words.")
    if wpm < 100:
        print("- Speak slightly faster.")
    if wpm > 170:
        print("- Slow down for clarity.")
    if features["jitter"] > 0.02:
        print("- Work on vocal stability (breathing exercises).")
    if features["pitch_std"] < 2:
        print("- Add more vocal variation.")
    if score > 80:
        print("- Excellent performance overall!")

    print("="*60)
# ============================================


def main(audio_file):
    text, filler_count, wpm, duration = run_whisper(audio_file)
    run_opensmile(audio_file)
    features = extract_features()
    score = generate_scores(filler_count, wpm, features)

    print_report(text, filler_count, wpm, duration, features, score)
    generate_graph(features, wpm, filler_count, score)

    if os.path.exists(OUTPUT_FILE):
        os.remove(OUTPUT_FILE)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python interview_ai_report.py answer.wav")
    else:
        main(sys.argv[1])
