#Date and time library
#-> Used when we need to work with date and time
#-> eg: Alarm app, reminders, calenders, etc

#Datetime module has three classes
#-> datetime.date for working with date
#-> datetime.time for working with time
#-> datetime.datetime for working with both date and time

#Example:

from datetime import datetime
now = datetime.now()
# print(f"Current date and time is {now}")
# print(f"Year: {now.year}")
# print(f"Month: {now.month}")
# print(f"Day: {now.day}")
# print(f"Hour: {now.hour}")
# print(f"minute{now.minute}")

#Formatting
# formatted = now.strftime("%d-%m-%y-%m-%h")
# print("Formatted Date:",formatted)
# print("Event Date:",event_date)

# Reminder for upcoming event

from datetime import datetime
evens = {
    "Project Deadline":"2025-12-20"
    "Meeting":"2025-9-18"
    "Exam":"2025-12-25"
}
today = datetime.now()
for event, date in events.items():
    event_date=datetime.strptime(date,"%Y-%m-%d")
    days_remaining = (event_date - today).days
    if days_remaining > 0:
        print(f"{event} is in {days_remaining} days.")
        else:
            print(f"{event} has passed")

#Example for timezone
from datetime import datetime
import pytz
boston_ty=pytz.timezone('America/New York')
nepal_ty=pytz.timezone('Asia/Kathmandu')
boston_time=datetime.now(boston_tz)
print("Boston time:", boston_time.strftime("%Y/%m/%d/%h:%M"))
nepal_time=datetime.now(nepal_tz)
print("Nepal Time", nepal_time.strftime("%Y/%M/%D/%H/%M"))