import os
import sys
import pyttsx3
import random
import subprocess
import requests
from datetime import datetime

# Constants
RUN_COMMANDS = {"run", "launch", "open"}
CLOSE_COMMANDS = {"close", "kill", "exit"}
EXIT_KEYWORDS = {"terminate", "quit", "exit"}
CAMERA_KEYWORDS = {"camera", "selfie", "photo"}
LINUX_PLATFORMS = {"linux", "linux2"}
COIN_OPTIONS = ["heads", "tails"]

# Platform detection
PLATFORM = sys.platform

# Initialize TTS engine
engine = pyttsx3.init()

def speak(text):
    """Centralized text-to-speech function."""
    print(text)
    engine.say(text)
    engine.runAndWait()

def get_user_input(prompt="How can I help you:"):
    """Get user input with TTS prompt."""
    speak(prompt)
    return input(prompt).strip().lower()

def open_chrome(search_query=None):
    """Open Chrome browser with optional search."""
    try:
        if search_query:
            search_query = search_query.replace(' ', '+')
            if PLATFORM in LINUX_PLATFORMS:
                cmd = f"google-chrome www.google.com/search?q={search_query}"
            elif PLATFORM == "darwin":
                cmd = f'open -a "Google Chrome" www.google.com/search?q={search_query}'
            elif PLATFORM == "win32":
                cmd = f"start chrome www.google.com/search?q={search_query}"
            else:
                speak("Unsupported platform for Chrome")
                return
        else:
            if PLATFORM in LINUX_PLATFORMS:
                cmd = "google-chrome"
            elif PLATFORM == "darwin":
                cmd = 'open -a "Google Chrome"'
            elif PLATFORM == "win32":
                cmd = "start chrome"
            else:
                speak("Unsupported platform for Chrome")
                return

        subprocess.Popen(cmd, shell=True)
        speak("Chrome opened successfully")
    except Exception as e:
        speak("Error opening Chrome. Please check if it's installed.")

def close_chrome():
    """Close Chrome browser."""
    try:
        if PLATFORM == "win32":
            os.system("taskkill /f /im chrome.exe")
        elif PLATFORM in LINUX_PLATFORMS:
            os.system("pkill chrome")
        elif PLATFORM == "darwin":
            os.system("pkill -f 'Google Chrome'")
        speak("Chrome closed")
    except Exception as e:
        speak("Error closing Chrome")

def open_notepad():
    """Open text editor."""
    try:
        if PLATFORM == "win32":
            os.system("start notepad")
        elif PLATFORM in LINUX_PLATFORMS:
            subprocess.Popen(["gedit"], shell=False)  # or xed, mousepad, etc.
        elif PLATFORM == "darwin":
            subprocess.Popen(["open", "-a", "TextEdit"])
        speak("Text editor opened")
    except Exception as e:
        speak("Error opening text editor")

def close_notepad():
    """Close text editor."""
    try:
        if PLATFORM == "win32":
            os.system("taskkill /f /im notepad.exe")
        elif PLATFORM in LINUX_PLATFORMS:
            os.system("pkill gedit")
        elif PLATFORM == "darwin":
            os.system("pkill -f TextEdit")
        speak("Text editor closed")
    except Exception as e:
        speak("Error closing text editor")

def open_paint():
    """Open paint application."""
    try:
        if PLATFORM == "win32":
            os.system("start mspaint")
        elif PLATFORM in LINUX_PLATFORMS:
            subprocess.Popen(["gimp"], shell=False)  # or kolourpaint, etc.
        elif PLATFORM == "darwin":
            subprocess.Popen(["open", "-a", "Preview"])
        speak("Paint application opened")
    except Exception as e:
        speak("Error opening paint application")

def close_paint():
    """Close paint application."""
    try:
        if PLATFORM == "win32":
            os.system("taskkill /f /im mspaint.exe")
        elif PLATFORM in LINUX_PLATFORMS:
            os.system("pkill gimp")
        elif PLATFORM == "darwin":
            os.system("pkill -f Preview")
        speak("Paint application closed")
    except Exception as e:
        speak("Error closing paint application")

def open_calculator():
    """Open calculator."""
    try:
        if PLATFORM in LINUX_PLATFORMS:
            try:
                subprocess.Popen(["gnome-calculator"], shell=False)
            except:
                subprocess.Popen(["bc"], shell=False)
        elif PLATFORM == "win32":
            subprocess.Popen(["calc"], shell=False)
        elif PLATFORM == "darwin":
            subprocess.Popen(["open", "-a", "Calculator"])
        speak("Calculator opened")
    except Exception as e:
        speak("Error opening calculator")

def close_calculator():
    """Close calculator."""
    try:
        if PLATFORM == "win32":
            os.system("taskkill /f /im calculator.exe")
        elif PLATFORM in LINUX_PLATFORMS:
            os.system("pkill gnome-calculator")
        elif PLATFORM == "darwin":
            os.system("pkill -f Calculator")
        speak("Calculator closed")
    except Exception as e:
        speak("Error closing calculator")

def open_camera():
    """Open camera application."""
    try:
        if PLATFORM == "win32":
            os.system("start microsoft.windows.camera:")
        elif PLATFORM in LINUX_PLATFORMS:
            subprocess.Popen(["cheese"], shell=False)  # or guvcview, etc.
        elif PLATFORM == "darwin":
            subprocess.Popen(["open", "-a", "Photo Booth"])
        speak("Camera opened")
    except Exception as e:
        speak("Error opening camera")

def show_date():
    """Show current date."""
    try:
        if PLATFORM == "win32":
            os.system("date /t")
        else:
            os.system("date")
        speak("Date displayed")
    except Exception as e:
        speak("Error showing date")

def show_time():
    """Show current time."""
    try:
        if PLATFORM == "win32":
            os.system("time /t")
        else:
            os.system("date +%T")
        speak("Time displayed")
    except Exception as e:
        speak("Error showing time")

def tell_joke():
    """Tell a joke."""
    joke = ("Write an essay on cricket the teacher told the class, Chintu finishes his work in five minutes, "
            "The teacher is impressed, she asks Chintu to read his essay aloud for everyone. Chintu reads "
            "'The cricket match is cancelled because of rain :D'")
    speak("This might make you laugh")
    speak(joke)

def get_weather(location):
    """Gets the current weather for a specified location."""
    try:
        url = f"https://wttr.in/{location}?format=%C+%t"
        return f"The weather in {location} is {requests.get(url, timeout=10).text.strip()}."
    except Exception as e:
        return f"Sorry, I couldn't fetch the weather. Error: {e}"

def play_coin_game():
    """Play heads or tails game."""
    speak("Let's play Heads or Tails")
    while True:
        try:
            user_choice = get_user_input("Heads or Tails (or 'quit' to exit):")
            if user_choice in ["quit", "exit"]:
                speak("Game ended")
                break

            if user_choice not in COIN_OPTIONS:
                speak("Please choose heads or tails")
                continue

            computer_choice = random.choice(COIN_OPTIONS)
            speak(f"You chose {user_choice}")
            speak(f"I chose {computer_choice}")

            if user_choice == computer_choice:
                speak("You win! You're good at this!")
            else:
                speak("I win! Better luck next time!")

        except KeyboardInterrupt:
            speak("Game interrupted")
            break
        except Exception as e:
            speak(f"Error in game: {e}")
            break

def process_command(user_input):
    """Process user command and execute appropriate action."""
    words = user_input.split()
    if not words:
        return False

    first_word = words[0]

    # Handle run/open commands
    if first_word in RUN_COMMANDS:
        if "chrome" in user_input or "browser" in user_input:
            search_query = get_user_input("What do you want to search:")
            open_chrome(search_query)
            return True
        elif "notepad" in user_input or "editor" in user_input:
            open_notepad()
            return True
        elif "paint" in user_input or "draw" in user_input:
            open_paint()
            return True
        elif "calculator" in user_input or "calc" in user_input:
            open_calculator()
            return True

    # Handle close commands
    elif first_word in CLOSE_COMMANDS:
        if "chrome" in user_input or "browser" in user_input:
            close_chrome()
            return True
        elif "notepad" in user_input or "editor" in user_input:
            close_notepad()
            return True
        elif "paint" in user_input or "draw" in user_input:
            close_paint()
            return True
        elif "calculator" in user_input or "calc" in user_input:
            close_calculator()
            return True

    # Handle exit
    elif first_word in EXIT_KEYWORDS:
        speak("Ok bye, see you later")
        return "exit"

    # Handle other commands
    else:
        if any(word in user_input for word in CAMERA_KEYWORDS):
            open_camera()
            return True
        elif "date" in user_input:
            show_date()
            return True
        elif "time" in user_input:
            show_time()
            return True
        elif "weather" in user_input:
            # Extract city name if provided (e.g., "weather in London")
            city = None
            if "in" in user_input:
                parts = user_input.split("in")
                if len(parts) > 1:
                    city = parts[1].strip()
            speak(get_weather(city))
            return True
        elif "joke" in user_input or "fun" in user_input:
            tell_joke()
            return True
        elif any(word in user_input for word in ["game", "coin", "heads", "tails", "play", "boring"]):
            play_coin_game()
            return True

    return False

def main():
    """Main program loop."""
    speak("Hello User")
    while True:
        user_input = get_user_input()
        result = process_command(user_input)
        if result == "exit":
            break
        elif not result:
            speak("Sorry, couldn't get that, please try another command")

if __name__ == "__main__":
    main()
