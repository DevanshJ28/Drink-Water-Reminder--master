💧 Drink Water Reminder — Python Desktop Notification App
📌 Overview

This is a simple Python-based desktop notification system that reminds users to drink water at regular intervals.
I built this project to promote healthy hydration habits, especially for people who work long hours on laptops and forget to drink water.

The script runs in the background and sends repeated notifications automatically every 2 hours, helping users stay hydrated throughout the day.

🚀 Features

🔔 Automatic desktop notifications

🔁 Repeats every 2 hours (interval can be changed easily)

💻 Runs silently in the background

🧠 Lightweight and beginner-friendly

✨ Works on Windows, macOS, and Linux

🛠 Uses the plyer library for cross-platform notifications

🧩 How It Works

The script uses an infinite loop (while True) to send a notification,
then waits 7200 seconds (2 hours),
and repeats the reminder forever.

Whenever the timer completes, the user receives a popup on their desktop saying:

“Please Drink Water 💧 — Stay hydrated!”

You can stop the script anytime using CTRL + C.


📜 Code Snippet (Main Logic)
import time
from plyer import notification

if __name__ == "__main__":
    while True:
        notification.notify(
            title="Please Drink Water 💧",
            message="Reminder: Drink water and stay hydrated! (8×8 rule: 8 glasses a day)",
            timeout=12
        )
        
        # Wait 2 hours before next reminder
        time.sleep(7200)

🛠 Requirements

Install the notification library:

pip install plyer


Python 3.8+ is recommended.

▶️ How to Run

Open a terminal or PowerShell in the project folder.

Run the command:

python drink_water_notifier.py


The script will now run silently and send reminders every 2 hours.

🧪 Quick Test Mode

Don't want to wait 2 hours?

Change this line:

time.sleep(7200)


to:

time.sleep(5)


This makes the notifier trigger every 5 seconds (for testing only).

🧠 Why I Built This

During long working or study hours, many people forget to drink water.
This small utility solves a real-life health problem with just a few lines of Python.

It is simple, practical, and effective — perfect for task automation and system utility projects.

🛤 Future Improvements

I plan to add the following enhancements:

GUI-based interval selection (Tkinter)

Sound alerts along with notifications

Water intake tracking & logging

System tray icon

Custom reminder messages

Cross-platform installer (.exe)

📄 License

This project is licensed under the MIT License, so it’s free to modify and use.