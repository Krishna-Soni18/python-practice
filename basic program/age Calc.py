import time
from calendar import isleap

def judge_leap_year(year):
    if isleap(year):
        return True
    else:
        return False

def month_days(month, leap_year):
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2 and leap_year:
        return 29
    elif month == 2 and not leap_year:
        return 28

name = input("Enter your name: ")

dob = input("Enter your Date Of Birth (DD/MM/YYYY): ")

dob_list = dob.split("/")
birth_day = int(dob_list[0])
birth_month = int(dob_list[1])
birth_year = int(dob_list[2])

localtime = time.localtime(time.time())
current_year = localtime.tm_year
current_month = localtime.tm_mon
current_day = localtime.tm_mday

years = current_year - birth_year
months = current_month - birth_month
days = current_day - birth_day

if days < 0:
    months -= 1
    prev_month = current_month - 1 if current_month > 1 else 12
    prev_year = current_year if current_month > 1 else current_year - 1
    days += month_days(prev_month, judge_leap_year(prev_year))

if months < 0:
    years -= 1
    months += 12

total_months = (years * 12) + months

total_days = 0
for y in range(birth_year, current_year):
    if judge_leap_year(y):
        total_days += 366
    else:
        total_days += 365

print(f"\n{name}'s age is {years} years, {months} months (or {total_months} total months), and {days} days.")
