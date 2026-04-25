import os
from dotenv import load_dotenv
from neurosity import NeurositySDK

load_dotenv()

neurosity = NeurositySDK({
    "device_id": os.getenv("NEUROSITY_DEVICE_ID")
})

neurosity.login({
    "email": os.getenv("NEUROSITY_EMAIL"),
    "password": os.getenv("NEUROSITY_PASSWORD")
})

print("Logged in")

info = neurosity.get_info()
print("Device info:", info)

status = neurosity.status_once()
print("Status:", status)