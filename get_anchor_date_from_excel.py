import pandas as pd

df = pd.read_csv('TCS.csv')

df['Date'] = pd.to_datetime(df['Date'], format='%d/%m/%Y')

df['Price'] = df['Price'].astype(str).str.replace(',', '').astype(float)

df = df.sort_values('Date')
print("Anchor Date from Excel")
print("Date  -> Closing Price")


anchor_day = 1
start_year = 2005
end_year = 2026


for year in range(start_year, end_year + 1):
    for month in range(1, 13):
        try:
            target_date = pd.to_datetime(f'{year}-{month:02d}-{anchor_day:02d}')
        except ValueError:
            continue

    month_data = df[(df['Date'].dt.year == year) & (df['Date'].dt.month == month) & (df['Date'] >= target_date)]

    if not month_data.empty:
        actual_row = month_data.iloc[0]
        actual_date = actual_row['Date']
        price = actual_row['Price']
            
        print(f"{target_date.date()} -> {actual_date.date()} -> Rs. {price}")