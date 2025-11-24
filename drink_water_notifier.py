import time
from plyer import notification

if __name__ == "__main__":
    while True:
        notification.notify(
            title="Please Drink Water 💧",
            message="Reminder: Drink water and stay hydrated! (8×8 rule: 8 glasses a day)",
            timeout=12
        )
        
        # wait 2 hours (7200 seconds)
        time.sleep(7200)
