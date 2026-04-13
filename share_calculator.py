import pandas as pd
import pandas_market_calendars as mcal
import math

start_date_str = '2005-04-01'
end_date_str = '2026-04-13'
anchor_day = 1

base_amount = 1000
step_amount = 1000
cycle_years = 1  # every 'n' years


df = pd.read_csv('TCS_1.csv')
df['Date'] = pd.to_datetime(df['Date'], format='%Y-%m-%d')
df['Price'] = df['Price'].astype(str).str.replace(',', '').astype(float)
df = df.set_index('Date').sort_index()
start_date = pd.to_datetime(start_date_str)
end_date = pd.to_datetime(end_date_str)

nse = mcal.get_calendar('BSE')
valid_days = nse.valid_days(start_date=start_date, end_date=end_date)
valid_days = [day.tz_localize(None) for day in valid_days]

pocket_balance = 0
total_shares = 0
total_invested = 0


current_target_date = pd.to_datetime(f"{start_date.year}-{start_date.month:02d}-{anchor_day}")
if current_target_date < start_date:
    current_target_date += pd.DateOffset(months=1)

while current_target_date <= end_date:
    
    actual_date = current_target_date

    while actual_date not in valid_days and actual_date <= end_date:
        actual_date += pd.Timedelta(days=1)
        
    if actual_date > end_date:
        break

    years_passed = actual_date.year - start_date.year

    if actual_date.month < start_date.month or (actual_date.month == start_date.month and actual_date.day < start_date.day):
        years_passed -= 1
        
    current_deposit = base_amount + ((max(0, years_passed) // cycle_years) * step_amount)
    
    price_slice = df.loc[:actual_date]

    if not price_slice.empty:
        share_price = price_slice.iloc[-1]['Price']
        
        total_available = pocket_balance + current_deposit
        shares_bought = math.floor(total_available / share_price)
        money_spent = shares_bought * share_price
        pocket_balance = total_available - money_spent
        total_invested += current_deposit
        
        if shares_bought > 0:
            total_shares += shares_bought
            print(f"Date: {actual_date.date()} | Deposit: Rs.{current_deposit} | Available: Rs.{total_available:.2f} | Share Price: Rs.{share_price} | Bought: {shares_bought} | Rem: Rs.{pocket_balance:.2f}")

    current_target_date += pd.DateOffset(months=1)

final_price_slice = df.loc[:end_date]
if not final_price_slice.empty:
    current_share_price = final_price_slice.iloc[-1]['Price']
else:
    current_share_price = 0

portfolio_value = total_shares * current_share_price

print(f"Total Invested Amount    : Rs. {total_invested}")
print(f"Total Shares Acquired    : {total_shares}")
print(f"Remaining Pocket Balance : Rs. {pocket_balance:.2f}")
print(f"Current Share Price      : Rs. {current_share_price}")
print(f"Total Portfolio Value    : Rs. {portfolio_value:.2f}")



# At Year1 , Month 04
# Current Deposit : Rs.1000
# Available Amount :  Rs.4000
# Bought 1 Shares
# Remaining Rs.500
# At Year1 , Month 07
# Current Deposit : Rs.1000
# Available Amount :  Rs.3500
# Bought 1 Shares
# Remaining Rs.0
# At Year1 , Month 11
# Current Deposit : Rs.1000
# Available Amount :  Rs.4000
# Bought 1 Shares
# Remaining Rs.500
# At Year2 , Month 02
# Current Deposit : Rs.1000
# Available Amount :  Rs.3500
# Bought 1 Shares
# Remaining Rs.0
# At Year2 , Month 06
# Current Deposit : Rs.1000
# Available Amount :  Rs.4000
# Bought 1 Shares
# Remaining Rs.500
# At Year2 , Month 09
# Current Deposit : Rs.1000
# Available Amount :  Rs.3500
# Bought 1 Shares
# Remaining Rs.0
# At Year3 , Month 01
# Current Deposit : Rs.2000
# Available Amount :  Rs.5000
# Bought 1 Shares
# Remaining Rs.1500
# At Year3 , Month 02
# Current Deposit : Rs.2000
# Available Amount :  Rs.3500
# Bought 1 Shares
# Remaining Rs.0
# At Year3 , Month 04
# Current Deposit : Rs.2000
# Available Amount :  Rs.4000
# Bought 1 Shares
# Remaining Rs.500
# At Year3 , Month 06
# Current Deposit : Rs.2000
# Available Amount :  Rs.4500
# Bought 1 Shares
# Remaining Rs.1000
# At Year3 , Month 08
# Current Deposit : Rs.2000
# Available Amount :  Rs.5000
# Bought 1 Shares
# Remaining Rs.1500
# At Year3 , Month 09
# Current Deposit : Rs.2000
# Available Amount :  Rs.3500
# Bought 1 Shares
# Remaining Rs.0
# At Year3 , Month 11
# Current Deposit : Rs.2000
# Available Amount :  Rs.4000
# Bought 1 Shares
# Remaining Rs.500
# At Year4 , Month 01
# Current Deposit : Rs.2000
# Available Amount :  Rs.4500
# Bought 1 Shares
# Remaining Rs.1000
# At Year4 , Month 03
# Current Deposit : Rs.2000
# Available Amount :  Rs.5000
# Bought 1 Shares
# Remaining Rs.1500
# At Year4 , Month 04
# Current Deposit : Rs.2000
# Available Amount :  Rs.3500
# Bought 1 Shares
# Remaining Rs.0
# At Year4 , Month 06
# Current Deposit : Rs.2000
# Available Amount :  Rs.4000
# Bought 1 Shares
# Remaining Rs.500
# At Year4 , Month 08
# Current Deposit : Rs.2000
# Available Amount :  Rs.4500
# Bought 1 Shares
# Remaining Rs.1000
# At Year4 , Month 10
# Current Deposit : Rs.2000
# Available Amount :  Rs.5000
# Bought 1 Shares
# Remaining Rs.1500
# At Year4 , Month 11
# Current Deposit : Rs.2000
# Available Amount :  Rs.3500
# Bought 1 Shares
# Remaining Rs.0
# At Year5 , Month 01
# Current Deposit : Rs.3000
# Available Amount :  Rs.5000
# Bought 1 Shares
# Remaining Rs.1500
# At Year5 , Month 02
# Current Deposit : Rs.3000
# Available Amount :  Rs.4500
# Bought 1 Shares
# Remaining Rs.1000
# At Year5 , Month 03
# Current Deposit : Rs.3000
# Available Amount :  Rs.4000
# Bought 1 Shares
# Remaining Rs.500
# At Year5 , Month 04
# Current Deposit : Rs.3000
# Available Amount :  Rs.3500
# Bought 1 Shares
# Remaining Rs.0
# At Year5 , Month 06
# Current Deposit : Rs.3000
# Available Amount :  Rs.6000
# Bought 1 Shares
# Remaining Rs.2500
# At Year5 , Month 07
# Current Deposit : Rs.3000
# Available Amount :  Rs.5500
# Bought 1 Shares
# Remaining Rs.2000
# At Year5 , Month 08
# Current Deposit : Rs.3000
# Available Amount :  Rs.5000
# Bought 1 Shares
# Remaining Rs.1500
# At Year5 , Month 09
# Current Deposit : Rs.3000
# Available Amount :  Rs.4500
# Bought 1 Shares
# Remaining Rs.1000
# At Year5 , Month 10
# Current Deposit : Rs.3000
# Available Amount :  Rs.4000
# Bought 1 Shares
# Remaining Rs.500
# At Year5 , Month 11
# Current Deposit : Rs.3000
# Available Amount :  Rs.3500
# Bought 1 Shares
# Remaining Rs.0
           