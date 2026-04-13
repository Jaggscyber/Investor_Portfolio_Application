import pandas_market_calendars as mcal

nse = mcal.get_calendar('BSE')

start_year = "2005"
end_year = "2026"

# Calendar for specific date range
schedule = nse.schedule(start_date=f'{start_year}-01-01', end_date=f'{end_year}-12-31')
valid_days = mcal.date_range(schedule, frequency='1D')

print(f"Total working days from {start_year} to {end_year} : {len(valid_days)}")

for day in valid_days[:200]:
    print(day.date())


# Total days in 2022 : 247
# 2022-01-03
# 2022-01-04
# 2022-01-05
# 2022-01-06
# 2022-01-07
# 2022-01-10
# 2022-01-11
# 2022-01-12
# 2022-01-13
# 2022-01-14
# 2022-01-17
# 2022-01-18
# 2022-01-19
# 2022-01-20
# 2022-01-21
# 2022-01-24
# 2022-01-25
# 2022-01-27
# 2022-01-28
# 2022-01-31
# 2022-02-01
# 2022-02-02
# 2022-02-03
# 2022-02-04
# 2022-02-07
# 2022-02-08
# 2022-02-09
# 2022-02-10
# 2022-02-11
# 2022-02-14