import os
import time
from dotenv import load_dotenv
from neurosity import NeurositySDK
from pythonosc.udp_client import SimpleUDPClient

load_dotenv()

CROWN_ID = os.getenv("CROWN_ID") or os.getenv("NEUROSITY_DEVICE_ID")
CROWN_EMAIL = os.getenv("CROWN_EMAIL") or os.getenv("NEUROSITY_EMAIL")
CROWN_PWD = os.getenv("CROWN_PWD") or os.getenv("NEUROSITY_PASSWORD")

UNITY_IP = os.getenv("UNITY_IP", "127.0.0.1")
FOCUS_PORT = int(os.getenv("FOCUS_PORT", "9001"))

if not CROWN_ID or not CROWN_EMAIL or not CROWN_PWD:
    raise RuntimeError("Missing CROWN_ID, CROWN_EMAIL, or CROWN_PWD in .env")

neurosity = NeurositySDK({
    "device_id": CROWN_ID
})

neurosity.login({
    "email": CROWN_EMAIL,
    "password": CROWN_PWD
})

osc = SimpleUDPClient(UNITY_IP, FOCUS_PORT)

print(f"Logged into Crown, streaming focus -> OSC /focus {UNITY_IP}:{FOCUS_PORT}")

def get_probability(payload):
    # Official shape is usually: {"probability": 0.51, ...}
    if isinstance(payload, dict):
        if "probability" in payload:
            return float(payload["probability"])

        # Defensive fallback if some SDK version nests it.
        data = payload.get("data")
        if isinstance(data, dict) and "probability" in data:
            return float(data["probability"])

    return None

def on_focus(payload):
    probability = get_probability(payload)
    if probability is None:
        print("Unexpected focus payload:", payload)
        return

    osc.send_message("/focus", probability)
    print(f"/focus {probability:.3f}", flush=True)

unsubscribe = neurosity.focus(on_focus)

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nStopping...")
finally:
    unsubscribe()