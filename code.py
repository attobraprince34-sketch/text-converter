from elevenlabs.client import ElevenLabs
import elevenlabs

client = ElevenLabs(api_key="sk_2835d5db82f20cbb19afdef02ddd122670b8bc959441ea0b")

audio = client.text_to_speech.convert(
    text= "ceci est un texte de prince généré par une intelligence artificielle avancée",
    voice_id= "21m00Tcm4TlvDq8ikWAM",
    model_id="eleven_multilingual_v2"
)

elevenlabs.play(audio)


