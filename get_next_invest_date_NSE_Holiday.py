import pandas as pd
import pandas_market_calendars as mcal

# 1. Load CSV
df = pd.read_csv('TCS_1.csv')
df['Date'] = pd.to_datetime(df['Date'], format='%Y-%m-%d')
df['Price'] = df['Price'].astype(str).str.replace(',', '').astype(float)

# Set Date 
df = df.set_index('Date')

# NSE Calendar
nse = mcal.get_calendar('BSE')
valid_days = nse.valid_days(start_date='2005-04-01', end_date='2026-04-13')
valid_days = [day.tz_localize(None) for day in valid_days] 

print("ACTUAL BUSINESS DATES ")
print("Target -> Actual Date -> Closing Price")

for year in range(2005, 2027):
    for month in range(1, 13):
        if year == 2005 and month < 5: continue
        if year == 2026 and month > 4: continue

        target_date = pd.to_datetime(f'{year}-{month:02d}-15')
        actual_date = target_date

        while actual_date not in valid_days:
            actual_date += pd.Timedelta(days=1)
            
        try:
            price = df.loc[actual_date, 'Price']
            print(f"{target_date.date()} -> {actual_date.date()} -> Rs. {price}")
        except KeyError:
            print(f"{target_date.date()} -> {actual_date.date()} -> [Data Not in CSV]")