#Water reminder app

import time
from plyer import notification

while True:
    notification.notify(
        title="Water Reminder",
        message="Time to drink water!"
    )
    time.sleep(3600)  # Sleep for 1 hour (3600 seconds)