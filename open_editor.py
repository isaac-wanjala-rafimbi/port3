"""Open only the verified portfolio login page, never an unrelated local app."""
import time
import webbrowser
from urllib.request import build_opener, ProxyHandler

url = "http://127.0.0.1:8127/admin/login/"
client = build_opener(ProxyHandler({}))
for _ in range(30):
    try:
        with client.open(url, timeout=1) as response:
            if response.geturl() == url and b"IRW Portfolio" in response.read(65536):
                webbrowser.open(url)
                break
    except OSError:
        pass
    time.sleep(0.5)
else:
    print("Portfolio login page unavailable. Check the server window.")
