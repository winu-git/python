import time
from datetime import datetime

while True:
    current_time = datetime.now().strftime("%H:%M:%S")
    print("Current Time:", current_time)
    time.sleep(5)
  
