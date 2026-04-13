import pandas as pd
import pandas_market_calendars as mcal

year='2025'
start_date=f'{year}-01-01'
end_date=f'{year}-12-31'

nse = mcal.get_calendar('BSE')

# Get Working Dates
working_dates = nse.valid_days(start_date=start_date, end_date=end_date).tz_localize(None)

# Get all day
all_days_in_year = pd.date_range(start=start_date, end=end_date)

# Find weekends 
weekend_dates = [date for date in all_days_in_year if date.dayofweek >= 5]

# Find public holiday
public_holiday_dates = [date for date in all_days_in_year if date.dayofweek < 5 and date not in working_dates]


total_working = len(working_dates)
total_weekends = len(weekend_dates)
total_public_holidays = len(public_holiday_dates)
total_non_working = total_weekends + total_public_holidays


print("1. Working days: ")

# Get first n dates

for date in working_dates[:30]: #n->15
    print(date.strftime('%Y-%m-%d'))

print(f"2. Total Weekends: {total_weekends} days")
print(f"3. Total Public Holidays: {total_public_holidays} days")
print(f"4. Total Working Dates: {total_working} days")
print(f"5. Total Non-Working: {total_non_working} days")
print(f"Year Total: {total_working + total_non_working} days")


# Print public holiday
print("6. Public Holiday List: ")
for holiday in public_holiday_dates:
    print(holiday.strftime('%Y-%m-%d (%A)'))


# 1. Working days: 
# 2025-01-01
# 2025-01-02
# 2025-01-03
# 2025-01-06
# 2025-01-07
# 2025-01-08
# 2025-01-09
# 2025-01-10
# 2025-01-13
# 2025-01-14
# 2025-01-15
# 2025-01-16
# 2025-01-17
# 2025-01-20
# 2025-01-21
# 2025-01-22
# 2025-01-23
# 2025-01-24
# 2025-01-27
# 2025-01-28
# 2025-01-29
# 2025-01-30
# 2025-01-31
# 2025-02-03
# 2025-02-04
# 2025-02-05
# 2025-02-06
# 2025-02-07
# 2025-02-10
# 2025-02-11
# 2. Total Weekends: 104 days
# 3. Total Public Holidays: 14 days
# 4. Total Working Dates: 247 days
# 5. Total Non-Working: 118 days
# Year Total: 365 days
# 6. Public Holiday List: 
# 2025-02-26 (Wednesday)
# 2025-03-14 (Friday)
# 2025-03-31 (Monday)
# 2025-04-10 (Thursday)
# 2025-04-14 (Monday)
# 2025-04-18 (Friday)
# 2025-05-01 (Thursday)
# 2025-08-15 (Friday)
# 2025-08-27 (Wednesday)
# 2025-10-02 (Thursday)
# 2025-10-21 (Tuesday)
# 2025-10-22 (Wednesday)
# 2025-11-05 (Wednesday)
# 2025-12-25 (Thursday)    