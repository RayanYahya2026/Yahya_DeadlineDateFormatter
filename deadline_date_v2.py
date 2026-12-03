#Version 2: Added deadline and date String formatting
# Deadline and Date Formatter - Version 2

from datetime import date

# Get event details
event_title = input("Enter event title: ").strip()
year = int(input("Enter year: "))
month = int(input("Enter month: "))
day = int(input("Enter day: "))

# Format the date
event_date = date(year, month, day)

formatted_title = event_title.upper()
formatted_date = f"{event_date.strftime('%B')} {event_date.day}, {event_date.year}"
formatted_month = event_date.strftime("%B")
weekday = event_date.strftime("%A")

# Display the formatted information
print("\nFormatted Output:")
print("Event:", formatted_title)
print("Date:", formatted_date)
print("Year:", event_date.year)
print("Month:", formatted_month)
print("Day:", event_date.day)
print("Weekday:", weekday)
