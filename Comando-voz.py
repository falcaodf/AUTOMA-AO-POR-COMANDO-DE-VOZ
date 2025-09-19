import speech_recognition as sr
from gtts import gTTS
import pyjokes
import wikipedia
import webbrowser
import os
import pygame
import uuid  # Para criar nomes únicos de arquivos de áudio

# Inicializa pygame mixer
pygame.mixer.init()

r = sr.Recognizer()

# Função para falar usando gTTS + pygame
def speak(text):
    tts = gTTS(text=text, lang='en')
    filename = f"voice_{uuid.uuid4().hex}.mp3"  # cria um arquivo único
    tts.save(filename)
    
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        continue
    
    try:
        os.remove(filename)  # remove arquivo depois de tocar
    except:
        pass

# Função para capturar áudio do microfone
def get_audio():
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        r.pause_threshold = 1
        print("I am listening...")
        audio = r.listen(source)
        try:
            text = r.recognize_google(audio)
            print("You said:", text)
            return text.lower()
        except Exception as e:
            print("Exception:", e)
            speak("Sorry, I did not get that")
            return ""

# Loop principal do assistente
while True:
    text = get_audio()
    
    if 'youtube' in text:
        speak('Opening YouTube')
        webbrowser.open('https://www.youtube.com')
    elif 'google' in text:
        speak('Opening Google')
        webbrowser.open('https://www.google.com')
    elif 'joke' in text:
        speak(pyjokes.get_joke())
    elif 'wikipedia' in text:
        speak('What do you want to search on Wikipedia?')
        query = get_audio()
        if query:
            try:
                result = wikipedia.summary(query, sentences=2)
                print(result)
                speak(result)
            except Exception as e:
                print("Wikipedia Error:", e)
                speak("Sorry, I could not find that.")
    elif 'exit please' in text:
        speak('Goodbye, till next time')
        break
