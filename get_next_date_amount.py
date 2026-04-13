import pandas as pd
import pandas_market_calendars as mcal
from datetime import datetime

start_date = pd.to_datetime('2022-08-15')
anchor_day = 14
base_sip = 1000
step_amount = 1000
cycle_years = 2

# Current date
simulated_today = pd.to_datetime('2026-04-10')

if simulated_today.day >= anchor_day: # Get next month
    target_month = simulated_today.month + 1 if simulated_today.month < 12 else 1
    target_year = simulated_today.year if simulated_today.month < 12 else simulated_today.year + 1
else:
    target_month = simulated_today.month
    target_year = simulated_today.year

target_date = pd.to_datetime(f'{target_year}-{target_month}-{anchor_day}')

# Find Next Business Date
nse = mcal.get_calendar('BSE')
valid_days = nse.valid_days(start_date=target_date, end_date=target_date + pd.Timedelta(days=15))

actual_invest_date = valid_days[0].tz_localize(None)

# Calculate SIP Amount with Cycle
years_passed = actual_invest_date.year - start_date.year
if actual_invest_date.month < start_date.month:
    years_passed -= 1

next_sip_amount = base_sip + ((max(0, years_passed) // cycle_years) * step_amount)

print(f"Target Date (Anchor): {target_date.date()}")
print(f"Actual Investment Date: {actual_invest_date.date()}")
print(f"Next SIP Amount : Rs. {next_sip_amount}")