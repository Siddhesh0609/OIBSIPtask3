import speech_recognition as sr
import datetime
import webbrowser

listener = sr.Recognizer()

def listen():
    try:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            print("🗣 You said:", command)
            return command
    except:
        return ""

print("🤖 Voice Assistant Started")
print("Say: hello | time | date | search youtube | stop")

while True:
    command = listen()

    if command == "":
        continue

    if "hello" in command:
        print("🤖 Assistant: Hello! Nice to meet you.")

    elif "your name" in command:
        print("🤖 Assistant: I am a beginner voice assistant built using Python.")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        print(f"🤖 Assistant: Current time is {time}")

    elif "date" in command:
        date = datetime.datetime.now().strftime("%d %B %Y")
        print(f"🤖 Assistant: Today's date is {date}")

    elif "search" in command:
        query = command.replace("search", "").strip()
        print(f"🤖 Assistant: Searching {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")

    elif "stop" in command or "exit" in command:
        print("🤖 Assistant: Goodbye!")
        break

    else:
        print("🤖 Assistant: Sorry, I did not understand that.")
