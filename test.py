import subprocess
import time

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
url = "https://megames074he.github.io/wul-intro/image.png"

# Start Chrome as a subprocess
proc = subprocess.Popen([chrome_path, url])

# Wait for 2 seconds
time.sleep(2)

# Terminate Chrome
proc.terminate()