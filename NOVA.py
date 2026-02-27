import speech_recognition as sr
import pyttsx3
import os
import random
import time
import threading
import webbrowser
import datetime
import subprocess


# Wave-style "Listening...." animation
def listening_wave(stop_event ,duration=5):
    frames = [
        "Listening.   ",
        "Listening..  ",
        "Listening... ",
        "Listening....",                #Frames for Listening Animation
        "Listening... ",
        "Listening..  ",
        "Listening.   "
    ]
    end_time = time.time() + duration
    while not stop_event.is_set() and time.time() < end_time:
            for frame in frames: 
                if stop_event.is_set():
                    break
                print(frame, end="\r", flush=True)
                time.sleep(0.3)
# Create Engine
def create_engine():
    engine = pyttsx3.init("sapi5")
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    return engine

# Speak
def speak(text):
    clear_line()
    print(f"NOVA: {text}")
    local_engine = create_engine()
    local_engine.say(text)
    local_engine.runAndWait()
    time.sleep(0.5)
    clear_line()

# Clearer the  old prompt or text
def clear_line():
    if os.name == "nt":             #"nt" -> windows10,11 etc
        os.system("cls")            #This for clean and clear console in windows
    else:
        os.system("clear")          #this is for Linux/Mac

#Listen
def listen(show_prompt =True,max_silence=10):
    if show_prompt:
        clear_line()
        stop_event = threading.Event()
        t = threading.Thread(target=listening_wave, args=(stop_event,9999))
        t.start()

        
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
          r.pause_threshold = 1
          audio = r.listen(source,timeout=max_silence, phrase_time_limit = 5)
          command = r.recognize_google(audio, language='en-IN')
          stop_event.set()
          t.join()
          clear_line()
          print(f"You said: {command}\r")
          return command.strip().lower()
    except sr.WaitTimeoutError:
        stop_event.set()
        t.join()
        clear_line()
        speak("Say something, sir.")
        return ""
    except sr.UnknownValueError:
        stop_event.set()
        t.join()
        return ""   

#Chrome Guide 
def execute_command(command):    
    #Opening Chrome through voice and Search manually
    if "nova open chrome" in command or "open chrome" in command:
        speak("Sure sir, chrome is Opening.")
        os.system("start chrome")
    # Search handler of diiferent webbrowser
    elif "search" in command:
        query = command.replace("search","").strip()
        # youtube search
        if "youtube" in command:
            query = command.replace("search","").replace("on youtube","").replace("open youtube and","").strip()

            if query:
                speak(f"Searching {query} on youtube,sir.")
                os.system(f'start chrome "https://www.youtube.com/results?search_query={query}"')
            else:
                speak("Please tell me what to search on youtube, sir.")
    # Google search
        elif "google" in command:
            query = command.replace("search","").replace("on google","").replace("open google and","").strip()
            if query:
                speak(f"Searching {query} on Google,sir.")
                os.system(f'start chrome "https://www.google.com/search?q={query}"')
            else:
                speak("Please tell me what to search, sir.")
    # WhatsApp
    elif "nova open whatsapp" in command or "open whatsapp" in command:
            speak("Sure sir, WhatsApp is Opening.")        
            try:
                subprocess.call("start whatsapp:",shell =True)         #this command for microsoft store or desktop version application only
            except Exception:
                speak("Sure sir, You dont have application,Whatsapp is Opening in browser.")
                webbrowser.open("https://web.whatsapp.com")          #If not available on local it open application on webbrowser

    # Time, Date and Day
    elif "time" in command or "date" in command or "day" in command:
        now = datetime.datetime.now()
            #Time
        if "time" in command or "what is the time right now" in command :
            current_time = now.strftime('%H:%M:%S')
            speak(f"Sir, the current time is {current_time}")
            # Date
        elif "date" in command or "what is the date today" in command :
            day = now.day
            month = now.strftime('%B')         #Full name of month
            year = now.year
            speak(f"Sir, today is {month} {day}, {year}")
            #Day
        elif "day" in command or "what is the day today" in command or "Which day is today" in command :
            current_day = now.strftime('%A')      #Full weekday name
            speak(f"Sir, today's day is {current_day}")

    # Youtube Open desktop shortcut
    elif "nova open youtube" in command or "open youtube" in command:
        try:
            shortcut_path = r"C:\Users\navyc\OneDrive\Desktop\YouTube.lnk"
            speak("Sure sir, Youtube is Opening.")
            os.system(f'start "" "{shortcut_path}"')

        except:
            speak("Sure sir, You dont have application,YouTube is Opening in browser.")
            webbrowser.open("https://www.youtube.com/")               #If not available on local it open application on webbrowser
    # System Shutting-down
    elif "shutdown" in command or "make the pc in shutdown mode" in command:
        speak("Shutting down the PC in 5 seconds, sir.")
        time.sleep(2)
        os.system("shutdown /s /t 5")
    # System restart
    elif "restart" in command or "make the pc in restart mode" in command:
        speak("Restarting the PC, sir.")
        os.system("shutdown /r /t 5")
    # Hello
    elif "hello" in command or "i am good" in command or "i am fine" in command:
        if "hello" in command or "hello nova how are you?" in command :
            speak("Hello sir,i'm fine and you?")
        else:
            speak("okay sir,what can i do for you sir")    

    # Exit
    elif "exit" in command or "stop" in command or "thank you" in command:
        speak("Sure sir, NOVA is signing off.")
        exit()
    # Abilities of NOVA
    elif "nova what can you do for me ?" in command or "your abilities" in command or "what can you do" in command:
        speak("Sir, I can do some limited task like I can open Chrome, WhatsApp, YouTube, search on Google or YouTube, tell you the time, date and day, restart or shutdown your PC, and greet you politely.")
    # Owner of NOVA(Creator)
    elif "who creates you nova" in command or "who are you?" in command or "tell me about your self":
        speak("Sir, i am nova, a command base personal AI, Created by Mr. Navy for his daily use.")

def greet_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        greeting ="Good morning sir."
    elif hour < 18:
        greeting = "Good afternoon sir."
    elif hour < 21:
        greeting = "Good evening sir."
    else:
        greeting = "Good night sir."
    speak(f"{greeting} Here is your ai voice assistant NOVA. What can I do for you?")

greet_user()

while True:
    command = listen()
    if command:
        execute_command(command)
