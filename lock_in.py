import subprocess
import webbrowser
import time

time.sleep(6)

# Open Claude in browser
webbrowser.open("https://claude.ai")

# Fullscreen Claude
subprocess.run(["osascript", "-e", 'tell application "Google Chrome" to activate'])
subprocess.run(["osascript", "-e", 'tell application "System Events" to keystroke "f" using {control down, command down}'])

# Open Spotify song
subprocess.run(["open", "spotify:track:2zYzyRzz6pRmhPzyfMEC8s"])

subprocess.run(["code", "/Users/jonathanchang/lock-in/welcome.md"])

# Fullscreen VS Code
subprocess.run(["osascript", "-e", 'tell application "Visual Studio Code" to activate'])
subprocess.run(["osascript", "-e", 'tell application "System Events" to keystroke "f" using {control down, command down}'])

# JARVIS greeting
subprocess.run(["say", "-v", "Samantha", "Welcome back sir. It's Claude, All systems are now operational and running at 100 percent efficiency. Let's build something great."])