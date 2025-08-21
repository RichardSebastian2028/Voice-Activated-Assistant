import speech_recognition as sr
import pyttsx3
from datetime import datetime

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()

def get_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("???? Speak Now...")
        audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            print("Sorry, I did not understand that.")
        except sr.RequestError as e:
            print(f"API Error; {e}")
    return ""

def get_name():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("???? What's your name?")
        audio = r.listen(source)
        try:
            name = r.recognize_google(audio)
            print(f"Your name is: {name}")
            return name
        except sr.UnknownValueError:
            print("Sorry, I did not catch your name.")
        except sr.RequestError as e:
            print(f"API Error; {e}")


def respond_to_command(command):
    if "hello" in command:
        speak("Hello! How can I assist you today?")
    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The current year is {now}")
    elif "your name" in command:
        speak("I am your voice assistant.")
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        return False
    else:
        speak("I am sorry, I can't help with that.")
    return True

def main():
    speak ("Voice assistant activated. How can I help you?")
    name  =speak("Whats your name?")
    
    while True:
        command = get_audio()
        if command and not respond_to_command(command):
            break

if __name__ == "__main__":
    main()# Voice Activated Assistant