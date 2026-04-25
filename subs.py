import os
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

print("Logged in")
print("Info:", neurosity.get_info())
print("Initial status:", neurosity.status_once())

unsubscribers = []

def sub(name, fn):
    def callback(data):
        print(f"\n[{name}]")
        print(data)

    unsubscribe = fn(callback)
    unsubscribers.append(unsubscribe)

sub("status", neurosity.status)
sub("signal_quality", neurosity.signal_quality)
sub("accelerometer", neurosity.accelerometer)
sub("calm", neurosity.calm)
sub("focus", neurosity.focus)
sub("power_by_band", neurosity.brainwaves_power_by_band)

# Use a real trained label here
unsubscribers.append(
    neurosity.kinesis("leftArm", lambda data: print("\n[KINESIS]", data))
)

try:
    print("Streaming for 60 seconds...")
    time.sleep(60)
finally:
    print("Unsubscribing...")
    for unsubscribe in unsubscribers:
        unsubscribe()
    print("Done")