# convetisseur de texte en fr 
import pyttsx3

engine = pyttsx3.init()

# regler la vitesse 
engine.setProperty('rate', 200)

texte_a_dire = " bonjour, je suis prince IT informaticien en côte d'ivoire , tu connais benjamin koffi ? "

engine.say(texte_a_dire)

engine.runAndWait()