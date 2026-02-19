import whisper

model = whisper.load_model("base")
res = model.transcribe("answer.wav")

text = res["text"]
segments = res["segments"]

# filler count
fillers = ["um", "uh", "so", "like"]
fill_count = sum(1 for w in text.split() if w.lower() in fillers)

# WPM
dur = res["segments"][-1]["end"]
words = len(text.split())
wpm = words / (dur / 60)

print("Transcript:", text)
print("Filler count:", fill_count)
print("WPM:", wpm)
