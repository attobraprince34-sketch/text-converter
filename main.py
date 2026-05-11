from gtts import gTTS
import os 

tts = gTTS(text="salut je suis prince IT", lang="fr")
tts.save("audio.mp3")

os.system("start audio.mp3")