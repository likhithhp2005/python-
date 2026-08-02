
from datetime import datetime, date, time, timedelta
import calendar

# -------------------------------
# Current Date and Time
# -------------------------------
now = datetime.now()

print("===== PYTHON DATE & TIME PROGRAM =====\n")

print("1. Current Date and Time")
print(now)

# -------------------------------
# Current Date
# -------------------------------
print("\n2. Current Date")
today = date.today()
print(today)

# -------------------------------
# Current Time
# -------------------------------
print("\n3. Current Time")
print(now.time())

# -------------------------------
# Create Specific Date
# -------------------------------
print("\n4. Create a Specific Date")
d = date(2026, 12, 25)
print(d)

# -------------------------------
# Create Specific Time
# -------------------------------
print("\n5. Create a Specific Time")
t = time(10, 30, 45)
print(t)

# -------------------------------
# Formatting Date and Time
# -------------------------------
print("\n6. Formatted Date and Time")
print("Date :", now.strftime("%d/%m/%Y"))
print("Time :", now.strftime("%H:%M:%S"))
print("Day  :", now.strftime("%A"))
print("Month:", now.strftime("%B"))
print("Year :", now.strftime("%Y"))

# -------------------------------
# Difference Between Two Dates
# -------------------------------
print("\n7. Difference Between Two Dates")
date1 = date(2026, 8, 2)
date2 = date(2026, 8, 20)

difference = date2 - date1
print("Difference =", difference.days, "days")

# -------------------------------
# Add Days
# -------------------------------
print("\n8. Add 10 Days")
future = today + timedelta(days=10)
print(future)

# -------------------------------
# Subtract Days
# -------------------------------
print("\n9. Subtract 7 Days")
past = today - timedelta(days=7)
print(past)

# -------------------------------
# Day of Week
# -------------------------------
print("\n10. Day of the Week")
print(today.strftime("%A"))

# -------------------------------
# Compare Dates
# -------------------------------
print("\n11. Compare Two Dates")

if date1 > date2:
    print("Date1 is later")
elif date1 < date2:
    print("Date2 is later")
else:
    print("Both dates are equal")

# -------------------------------
# Age Calculation
# -------------------------------
print("\n12. Age Calculation")

birth = date(2005, 10, 15)

age = today.year - birth.year

if (today.month, today.day) < (birth.month, birth.day):
    age -= 1

print("Age =", age)

# -------------------------------
# Leap Year
# -------------------------------
print("\n13. Leap Year Check")

year = int(input("Enter Year: "))

if calendar.isleap(year):
    print(year, "is a Leap Year")
else:
    print(year, "is Not a Leap Year")

print("\n===== END OF PROGRAM =====")