import os
import csv
import time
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

out = open("raw_eeg.csv", "w", newline="")
writer = csv.writer(out)

# Crown channel order from device info is usually what you should trust.
info = neurosity.get_info()
print(info)

writer.writerow(["timestamp", "channel_index", "sample_index", "value"])

def on_raw(epoch):
    timestamp = epoch.get("timestamp")
    data = epoch.get("data", [])

    for channel_i, channel_samples in enumerate(data):
        for sample_i, value in enumerate(channel_samples):
            writer.writerow([timestamp, channel_i, sample_i, value])

unsubscribe = neurosity.brainwaves_raw(on_raw)

try:
    time.sleep(30)
finally:
    unsubscribe()
    out.close()