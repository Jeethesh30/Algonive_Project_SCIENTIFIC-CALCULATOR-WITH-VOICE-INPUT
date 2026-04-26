import speech_recognition as sr
import pyttsx3
from text_calculator import calculate

# Initialize recognizer and text-to-speech engine
recognizer = sr.Recognizer()
try:
    tts_engine = pyttsx3.init()
except Exception as e:
    print(f"Warning: TTS initialization failed: {e}")
    tts_engine = None

def speak(text):
    print(f"AI: {text}")
    if tts_engine:
        try:
            tts_engine.say(text)
            tts_engine.runAndWait()
        except:
            pass

def listen():
    with sr.Microphone() as source:
        print("\n🎤 Listening for expression...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)
        try:
            query = recognizer.recognize_google(audio)
            print(f"You: {query}")
            return query
        except sr.UnknownValueError:
            speak("Sorry, I did not understand that.")
            return None
        except sr.RequestError:
            speak("Sorry, the speech service is unavailable.")
            return None
        except Exception as e:
            print(f"Mic error: {e}")
            return None

def main():
    speak("Welcome to your Scientific Voice Calculator.")
    print("Commands: Stop, Exit, Quit to close.")
    
    while True:
        expr = listen()
        if expr:
            if expr.lower() in ["exit", "quit", "close", "stop"]:
                speak("Goodbye!")
                break
            
            result = calculate(expr)
            message = f"The result is {result}"
            speak(message)
            print(f"Result: {result}")

if __name__ == "__main__":
    main()
