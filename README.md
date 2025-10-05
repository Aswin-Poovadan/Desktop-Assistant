# 🖥️ Desktop Assistant

A voice-enabled desktop assistant that performs various actions based on your text commands. This intelligent assistant can open applications, perform web searches, tell jokes, play games, and provide weather information using voice feedback!

## ✨ Features

### Core Functionality
- **🌐 Web Browser**: Open Chrome browser with optional Google search
- **📝 Text Editor**: Launch Notepad or default text editor
- **🎨 Paint Application**: Open Paint for drawing and editing
- **🧮 Calculator**: Quick access to system calculator
- **📷 Camera**: Launch camera application for photos
- **🎲 Games**: Play interactive "Heads or Tails" coin flip game
- **😂 Entertainment**: Tell jokes for fun moments
- **🌤️ Weather**: Get current weather for any city worldwide
- **🕒 Utilities**: Display current date and time

### Smart Features
- **🔊 Voice Responses**: Every action provides audio feedback
- **🌍 Cross-Platform**: Works on Windows, Linux, and macOS
- **🎯 Natural Commands**: Understands various command formats
- **🛡️ Error Handling**: Graceful error recovery with helpful messages
- **⚡ Fast Response**: Quick command processing and execution

## 🚀 Quick Start

### Prerequisites
- **Python 3.8 or higher**
- **Internet connection** (for weather feature)
- **Required Python packages**:
  - `pyttsx3` - Text-to-speech functionality
  - `requests` - Weather API calls

### Installation

1. **Clone or download** this repository
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **For Linux users** (if TTS errors occur):
   ```bash
   sudo apt-get update && sudo apt-get install espeak
   ```

4. **Run the assistant**:
   ```bash
   python prog.py
   ```

## 📖 Usage Guide

### Basic Commands

#### Application Control
```
open chrome              # Opens Chrome browser
open notepad             # Opens text editor (Notepad on Windows)
open paint               # Opens Paint application
open calculator          # Opens calculator app
open camera              # Opens camera for photos

close chrome             # Closes Chrome browser
close notepad            # Closes text editor
close paint              # Closes Paint application
close calculator         # Closes calculator
```

#### Web Search
```
open chrome              # Will prompt for search query
run chrome               # Alternative command
launch browser           # Alternative command
```

#### Entertainment & Games
```
tell joke                # Tells a random joke
tell me a joke            # Alternative command
play game                # Starts Heads or Tails game
heads or tails           # Alternative game commands
coin game                # Alternative game commands
```

#### Weather Information
```
weather                  # Prompts for city name
weather in London        # Gets weather for London
weather in New York      # Gets weather for New York
weather in Tokyo         # Gets weather for Tokyo
```

#### Date & Time
```
what time is it          # Shows current time
what date is it          # Shows current date
show time                # Alternative time command
show date                # Alternative date command
```

#### System Commands
```
quit                     # Exits the assistant
exit                     # Alternative exit command
terminate                # Alternative exit command
```

### Voice Interaction
- The assistant **speaks all responses** and prompts
- **Type your commands** when prompted
- Voice feedback confirms every action
- Clear audio responses for all operations

### Game Instructions
**Heads or Tails Game:**
- Type `heads` or `tails` to make your choice
- Type `quit` or `exit` to stop playing
- The assistant announces both choices and winner
- Voice feedback makes it interactive and fun

## 🔧 How It Works

### Architecture
- **Command Processing**: Parses text input to identify commands
- **Platform Detection**: Automatically detects Windows/Linux/macOS
- **Cross-Platform Execution**: Uses appropriate commands for each OS
- **Voice Synthesis**: Converts all text responses to speech
- **Error Recovery**: Handles failures gracefully with user feedback

### Technical Details
- **Language**: Python 3.8+
- **TTS Engine**: pyttsx3 (offline text-to-speech)
- **Weather API**: wttr.in (free, no API key required)
- **Platform Support**: Windows, Linux, macOS
- **Dependencies**: Minimal external packages

## 🐛 Troubleshooting

### Common Issues

#### TTS (Text-to-Speech) Problems
**Linux Users:**
```bash
sudo apt-get install espeak
sudo apt-get install python3-pyaudio  # If audio issues persist
```

**Windows/macOS Users:**
- Ensure `pyttsx3` is properly installed
- Try reinstalling: `pip uninstall pyttsx3 && pip install pyttsx3`
- Check system audio settings

#### Application Opening Issues
- **Windows**: Verify applications are installed (Chrome, Notepad, Paint, Calculator)
- **Linux**: Check if alternative applications are available:
  - Text editor: `gedit`, `xed`, `mousepad`
  - Paint: `gimp`, `kolourpaint`
  - Calculator: `gnome-calculator`, `bc`
  - Camera: `cheese`, `guvcview`
- **macOS**: Ensure default applications are available

#### Weather Feature Issues
- **No Internet**: Weather requires internet connection
- **Invalid City**: Check spelling and try alternative names
- **API Errors**: wttr.in service may be temporarily unavailable

#### Permission Errors
- **Windows**: Run command prompt as administrator
- **Linux/macOS**: Use `sudo` for system-level commands
- **Application Access**: Ensure user has permission to launch applications

### Error Messages
- **"Sorry, couldn't get that"**: Command not recognized
- **"Error opening [app]"**: Application not found or permission denied
- **Weather errors**: Network issues or invalid location

## 📁 Project Structure

```
Desktop-Assistant/
├── prog.py              # Main assistant program
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
└── LICENSE             # Project license
```

## 🛠️ Development

### Code Structure
The program is organized into focused functions:
- **speak()**: Handles all text-to-speech output
- **get_user_input()**: Manages user input with voice prompts
- **Application functions**: Open/close specific applications
- **Utility functions**: Date, time, weather, jokes, games
- **process_command()**: Main command parser and dispatcher
- **main()**: Program entry point and loop

### Adding New Features
1. Create a new function for the feature
2. Add command recognition in `process_command()`
3. Update command constants if needed
4. Test on all supported platforms

### Platform-Specific Code
The assistant uses `sys.platform` to detect the operating system and execute appropriate commands for:
- **Windows** (`win32`): Uses `start`, `taskkill`, system commands
- **Linux** (`linux`, `linux2`): Uses subprocess with specific app names
- **macOS** (`darwin`): Uses `open -a` and `pkill` commands

## 📊 Dependencies

### Required Packages
- **pyttsx3**: Offline text-to-speech synthesis
- **requests**: HTTP library for weather API calls
- **Standard Library**: os, sys, subprocess, random, datetime

### System Requirements
- **Python 3.8+**: Modern Python version required
- **Internet Connection**: Required for weather feature
- **Audio System**: Working speakers/headphones for voice feedback
- **Applications**: Target applications must be installed

## 🤝 Contributing

This project was created as part of the "Specialist in Python" course by IIEC RISE, mentored by Mr. Vimal Daga.

### Ways to Contribute
- Report bugs or suggest improvements
- Add support for new applications
- Improve cross-platform compatibility
- Enhance error handling and user experience
- Add new features or commands

## 📄 License

This project is open-source. See LICENSE file for details.

## 🙏 Acknowledgments

- **Course**: Specialist in Python (Day 4)
- **Organization**: IIEC RISE
- **Mentor**: Mr. Vimal Daga (World Record Holder)
- **Weather API**: wttr.in for free weather data
- **TTS Engine**: pyttsx3 for offline speech synthesis

---

**🎉 Happy Assisting!**

*Start the assistant with `python prog.py` and enjoy voice-controlled desktop automation!*
