import speech_recognition as sr
import pyttsx3
from text_calculator import calculate

# Mocking sr.Microphone and recognizer.listen for testing without hardware
class MockMicrophone:
    def __enter__(self): return self
    def __exit__(self, *args): pass

class MockRecognizer:
    def __init__(self, expression="5 plus 10"):
        self.expression = expression
    def listen(self, source): return "fake_audio"
    def recognize_google(self, audio):
        return self.expression
    def adjust_for_ambient_noise(self, source, duration=0.5): pass

# Patching
sr.Microphone = MockMicrophone

def run_test(expr_to_mock):
    print(f"\n--- Testing Expression: '{expr_to_mock}' ---")
    sr.Recognizer = lambda: MockRecognizer(expr_to_mock)
    
    recognizer = sr.Recognizer()
    try:
        # Mocking listen specifically
        with sr.Microphone() as source:
            audio = recognizer.listen(source)
            query = recognizer.recognize_google(audio)
            print(f"Heard: {query}")
            
            result = calculate(query)
            print(f"Result: {result}")
            return result
    except Exception as e:
        print(f"Test failed: {e}")
        return None

def main():
    test_cases = [
        "5 plus 10",
        "10 times 5",
        "square root of 16",
        "2 to the power of 3",
        "sin of pi over 2",
        "5 factorial",
        "log of 100"
    ]
    
    for tc in test_cases:
        run_test(tc)

if __name__ == "__main__":
    main()

