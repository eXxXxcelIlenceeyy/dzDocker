import time
import urllib.request

url = "http://web-service:8000/"

print("Client started, waiting for server...")
time.sleep(3)

while True:
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=3) as response:
            # Выводим в лог факт успешного подключения
            print("[INFO] Connected to HTML server successfully!")
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
    
    time.sleep(5)
