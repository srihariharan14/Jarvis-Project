import pyttsx3
import speech_recognition as sr
import webbrowser
import musicLibrary
import requests

engine = pyttsx3.init()
r = sr.Recognizer()
news_api_key = "0b882bdbf8d748e0b6e3f80ffd63777f7"  # Replace with your actual News API key

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if c.lower().startswith("open youtube"):
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif c.lower().startswith("open google"):
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
        speak(f"Playing {song}")

    elif "news" in c.lower():
        speak("Here are the latest news headlines.")
        response = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={news_api_key}")
        if response.status_code == 200:
            # Parse the JSON response
            data = response.json()

            # Extract articles
            articles = data.get("articles", [])

            # Print the top headlines
            for article in articles:
                speak(article["title"])
        
    else:
        speak("Sorry, I didn't understand that command.")

if __name__ == "__main__":
    speak("Initializing Jarvis...How can I assist you today?")
    while True:
    # Listen for the wake word "Jarvis"
    # Obtain audio from the microphone
       
        
        print("Processing...")
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = r.listen(source, timeout=2, phrase_time_limit=5)
            word = r.recognize_google(audio)
            if (word.lower() == "jarvis"):
                speak("Yes, how can I help you?")
                # Listen for the user's command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=10)
                    command = r.recognize_google(audio)

                    processCommand(command)
                 
        except Exception as e:
            print("Error; {0}".format(e))