import json
import sys
import threading
import urllib.request

from app.gemini import settings


def send(url, lead):
    body = {key: lead[key] for key in ("name", "service", "category")}
    request = urllib.request.Request(url, json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(request, timeout=5).close()
        print("Lead sent to n8n")
    except Exception as error:
        print("n8n unavailable:", type(error).__name__)


def notify(lead):
    if "pytest" in sys.modules:
        return
    try:
        url = settings().get("N8N_WEBHOOK_URL")
    except OSError:
        return
    if url:
        threading.Thread(target=send, args=(url, lead), daemon=True).start()
