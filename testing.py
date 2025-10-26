import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary # Assumes you have created this file (Step 2)
import requests
import time

# --- Global Initialization ---
r = sr.Recognizer()
engine = pyttsx3.init()
# Replace with your actual News API key
news_api_key = "0b882bdbf8d748e0b6e3f80ffd63777f7"

# --- Helper Functions ---

def speak(text):
    """Function to speak the given text, ensuring engine reliability."""
    engine.say(text)
    engine.runAndWait()
    # Explicitly stop the engine to prevent blocking/hanging on subsequent calls
    engine.stop()

def listen_for_command(timeout=5, phrase_time_limit=8):
    """Listens for a user command and returns the transcribed text."""
    with sr.Microphone() as source:
        # Crucial: Adjust for noise BEFORE listening starts
        r.adjust_for_ambient_noise(source, duration=1.0)
        print("Jarvis Active. Awaiting command...")
        
        try:
            audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            print("Recognizing...")
            command = r.recognize_google(audio).lower()
            return command
        
        except sr.WaitTimeoutError:
            print("No speech detected within the timeout.")
            return ""
        except sr.UnknownValueError:
            print("Could not understand audio.")
            return "UNKNOWN" # Use a specific string for 'not understood'
        except sr.RequestError as e:
            print(f"Network error: Could not request results; {e}")
            return "ERROR"


def processCommand(c):
    """Executes the action based on the recognized command."""
    if c == "UNKNOWN" or c == "ERROR":
        # Do not speak if the error has already been handled in listen_for_command
        return
        
    if c.startswith("open youtube"):
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    
    elif c.startswith("open google"):
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
        
    elif c.startswith("play"):
        # Expects command like "play believer"
        parts = c.split(" ")
        if len(parts) > 1:
            song_key = parts[1]
            if song_key in musicLibrary.music:
                link = musicLibrary.music[song_key]
                webbrowser.open(link)
                speak(f"Playing {song_key}")
            else:
                speak(f"Sorry, I don't have the song {song_key} in my library.")
        else:
            speak("Please specify which song to play.")

    elif "news" in c:
        speak("Here are the top three news headlines.")
        try:
            response = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={news_api_key}")
            
            if response.status_code == 200:
                data = response.json()
                articles = data.get("articles", [])
                
                # Speak only the top 3 headlines
                for i, article in enumerate(articles[:3]):
                    speak(f"Headline {i+1}: {article.get('title', 'No title available')}")
            else:
                 speak("Sorry, I could not fetch the news due to an API error.")

        except requests.exceptions.RequestException:
            speak("A network error occurred while trying to fetch the news.")
    
    else:
        speak("Sorry, I didn't understand that command.")


# --- Main Program Loop ---

if __name__ == "__main__":
    speak("Initializing Jarvis. How can I assist you today?")
    
    while True:
        # Listen for the wake word "Jarvis"
        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=0.5) # Quick noise adjustment
                print("\nListening for wake word 'Jarvis'...")
                # Short listen for just the wake word
                audio = r.listen(source, timeout=2, phrase_time_limit=2)
            
            # Recognize the short audio phrase
            wake_word_phrase = r.recognize_google(audio).lower()
            print(f"Wake word phrase: {wake_word_phrase}")

            if "jarvis" in wake_word_phrase:
                speak("Yes, I am listening.")
                
                # Listen for the actual command using the dedicated function
                command = listen_for_command()
                
                if command:
                    print(f"User query: {command}")
                    processCommand(command)
                
            else:
                 print("Wake word not detected.")
        
        # Specific exception handling for the wake word phase
        except sr.WaitTimeoutError:
            # This is common and fine; it means no one spoke the wake word.
            pass 
        except sr.UnknownValueError:
            # Voice detected but Google couldn't understand it
            print("Did not recognize the wake word phrase.")
        except sr.RequestError as e:
            print(f"Wake word recognition failed: {e}")
        
        # Optional: Add a small delay to prevent rapid looping and CPU usage
        time.sleep(0.5)