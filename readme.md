# 🎙️ Projet Text-to-Speech - Prince IT

Ce projet Python transforme du texte en voix avec deux moteurs :
- 🔊 gTTS (Google Text-to-Speech - en ligne)
- 🗣️ pyttsx3 (hors ligne)

---

## 📁 Structure du projet

```
project/
│
├── main.py   # Version gTTS (en ligne)
├── app.py    # Version pyttsx3 (hors ligne)
└── audio.mp3 # Fichier audio généré
```

---

# 🔊 main.py (gTTS - en ligne)

Ce fichier utilise Google Text-to-Speech pour générer un fichier audio.

```python
from gtts import gTTS
import os 

tts = gTTS(text="salut je suis prince IT", lang="fr")
tts.save("audio.mp3")

os.system("start audio.mp3")
```

⚠️ Fonctionnement :
- Nécessite Internet 🌐
- Génère un fichier audio `audio.mp3`
- Lecture automatique du fichier

---

# 🗣️ app.py (pyttsx3 - hors ligne)

Ce fichier utilise une voix locale avec contrôle de vitesse.

```python
import pyttsx3

engine = pyttsx3.init()

# régler la vitesse
engine.setProperty('rate', 200)

texte_a_dire = "bonjour, je suis prince IT informaticien en côte d'ivoire , tu connais benjamin koffi ?"

engine.say(texte_a_dire)
engine.runAndWait()
```

⚙️ Fonctionnement :
- Fonctionne sans Internet 🔌
- Contrôle de la vitesse de lecture
- Lecture directe du texte

---

# 🚀 Installation

```bash
pip install gtts pyttsx3
```

---

# ▶️ Exécution

```bash
python main.py
python app.py
```

---

# ⚡ Fonctionnalités

- 🔊 Texte → Audio
- 🌐 Mode en ligne (gTTS)
- 🔌 Mode hors ligne (pyttsx3)
- ⚡ Contrôle de la vitesse
- 🗣️ Lecture automatique

---

# 👨‍💻 Auteur

Prince IT 🇨🇮  
Informaticien

---

# 📜 Licence

Projet éducatif libre.