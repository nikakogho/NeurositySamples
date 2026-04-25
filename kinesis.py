import os
import time
from dotenv import load_dotenv
from neurosity import NeurositySDK

load_dotenv()

neurosity = NeurositySDK({
    "device_id": os.environ["NEUROSITY_DEVICE_ID"]
})

neurosity.login({
    "email": os.environ["NEUROSITY_EMAIL"],
    "password": os.environ["NEUROSITY_PASSWORD"]
})

def on_left_arm(_data):
    print("LEFT!", flush=True)

unsubscribe = neurosity.kinesis("leftArm", on_left_arm)

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    unsubscribe()