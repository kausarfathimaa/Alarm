from datetime import datetime
import time
from playsound import playsound

# Take alarm time from user
alarm_time = input("Enter Alarm Time (HH:MM:SS): ")

print("Alarm set for:", alarm_time)

# Keep checking current time
while True:
    current_time = datetime.now().strftime("%H:%M:%S")

    print("Current Time:", current_time)

    # Check if current time matches alarm time
    if current_time == alarm_time:
        print("\nALARM! WAKE UP!")

        # Play alarm sound
        playsound("alarm.mp3.mp3")

        break

    # Wait for 1 second before checking again
    time.sleep(1)

print("Alarm Stopped.")