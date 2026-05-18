import whisper

model = whisper.load_model("turbo")

result = model.transcribe("gs1.mp3", language="ru", fp16=False)

print(result["text"])
