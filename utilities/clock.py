"""Live rainbow-coloured digital clock. Press Ctrl+C to stop."""
import random
import time

COLORS = ["\033[91m", "\033[92m", "\033[93m", "\033[94m", "\033[95m", "\033[96m"]
RESET = "\033[0m"

try:
    while True:
        print(random.choice(COLORS) + time.strftime("%H:%M:%S") + RESET, end="\r")
        time.sleep(1)
except KeyboardInterrupt:
    print("\nClock stopped.")
