# # # tts/generate_audio_gtts.py

# # from gtts import gTTS
# # import os

# # def generate_audio(narrations, output_dir="audio"):
# #     os.makedirs(output_dir, exist_ok=True)

# #     for i, narration in enumerate(narrations, start=1):
# #         tts = gTTS(text=narration, lang='en', slow=False)
# #         filename = f"{output_dir}/subpoint{i}.mp3"
# #         tts.save(filename)
# #         print(f"✅ Saved: {filename}")



# # tts/generate_audio_gtts.py

# from gtts import gTTS
# import os

# def generate_audio(narrations, output_dir="output/aiml/audio"):
#     os.makedirs(output_dir, exist_ok=True)

#     for i, narration in enumerate(narrations, start=1):
#         tts = gTTS(text=narration, lang='en', slow=False)
#         filename = os.path.join(output_dir, f"{str(i).zfill(2)}_subpoint{i}.mp3")
#         tts.save(filename)
#         print(f"✅ Saved: {filename}")



# tts/generate_audio_gtts.py
from gtts import gTTS
import os

def generate_audio(narrations, output_dir="output/aiml/audio"):
    os.makedirs(output_dir, exist_ok=True)
    for i, narration in enumerate(narrations, start=1):
        tts = gTTS(text=narration, lang="en", slow=False)
        filename = os.path.normpath(os.path.join(output_dir, f"{str(i).zfill(2)}_subpoint{i}.mp3"))
        tts.save(filename)
        print(f"✅ Saved: {filename}")
