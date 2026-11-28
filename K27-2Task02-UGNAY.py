import datetime

event_title= input("Enter event: ")
year = int(input("Enter year: "))
month = int(input("Enter month: "))
day = int(input("Enter day: "))

date = datetime.date(year, month, day)
month_name = date.strftime("%B")
weekday = date.strftime("%A")

print("FORMATTED OUTPUT")
print("Event:", event_title.strip().upper())
print("Date:", month_name, day, ",", year)
print("Year:", year)
print("Month:", month_name)
print("Day:", day)
print("Weekday:", weekday)
