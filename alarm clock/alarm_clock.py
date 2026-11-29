import time
from datetime import datetime
import platform

def set_alarm(alarm_time):
    print(f"Alarm set to {alarm_time}. Waiting....")

    while True:
        current_time = datetime.now().strftime("%H:%M:%S")

        if alarm_time == current_time:
            print("\nWake up! Time up!!")
            play_sound()
            break

        time.sleep(1)

def play_sound():
    if platform.system() == "Windows":
        import winsound
        for _ in range(5):
            winsound.Beep(1000, 200)
    else:
        for _ in range(5):
           print("\a", end="", flush=True)
           time.sleep(0.5)

if __name__ == "__main__":
    target_time = input("Enter the alarm in the 24 hour format of HH:MM:SS\n")
    set_alarm(target_time)
