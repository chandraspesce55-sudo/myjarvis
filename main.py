import speech_recognition as sr
import webbrowser
import pyttsx3
import os
import time
import pygame
from gtts import gTTS

import musicLibrary

# =====================
# BROWSER SETUP (FIX)
# =====================
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

if os.path.exists(CHROME_PATH):
    browser = webbrowser.get(f'"{CHROME_PATH}" %s')
elif os.path.exists(EDGE_PATH):
    browser = webbrowser.get(f'"{EDGE_PATH}" %s')
else:
    browser = webbrowser

# =====================
# INITIALIZATION
# =====================
recognizer = sr.Recognizer()
recognizer.pause_threshold = 0.8
recognizer.dynamic_energy_threshold = True
recognizer.energy_threshold = 300



# =====================
# SPEAK FUNCTIONS
# =====================
def speak(text):
    speak_gtts(text)


def speak_gtts(text):
    print("Jarvis:", text)
    tts = gTTS(text)
    tts.save("temp.mp3")

    pygame.mixer.init()
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.quit()
    os.remove("temp.mp3")

# =====================
# LISTEN FUNCTION
# =====================
def listen(timeout=5, phrase_time_limit=6):
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.4)
            audio = recognizer.listen(
                source,
                timeout=timeout,
                phrase_time_limit=phrase_time_limit
            )
        return recognizer.recognize_google(audio).lower()
    except:
        return ""



# =====================
# STARTUP
# =====================
speak("Initializing Jarvis")

# =====================
# MAIN LOOP
# =====================
while True:
    print("Waiting for wake word...")
    wake = listen()

    if "jarvis" in wake:
        speak("Ya")
        time.sleep(0.5)

        print("Listening for command...")
        command = listen(timeout=6, phrase_time_limit=7)
        print("You:", command)


        if command == "":
            speak("I did not hear any command")
            continue

        # -----------------
        # COMMANDS
        # -----------------
        elif "open google" in command:
            speak("Opening Google")
            browser.open("https://www.google.com")

        elif "open youtube" in command:
            speak("Opening YouTube")
            browser.open("https://www.youtube.com")

        elif "play" in command:
            song = command.replace("play", "").strip()
            if song in musicLibrary.music:
                speak(f"Playing {song}")
                browser.open(musicLibrary.music[song])
            else:
                speak("Song not found in library")

        elif "time" in command:
            current_time = time.strftime("%I:%M %p")
            speak(f"The time is {current_time}")

        elif "exit" in command or "shutdown" in command or "stop" in command:
            speak("Shutting down")
            break

        else:
            speak("This command is not supported yet")

    time.sleep(0.2)
