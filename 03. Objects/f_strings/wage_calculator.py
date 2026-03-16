"""
Calculate your wage!
"""

# Fetch User Inputs
start_hh = int(input("Starting Hour: "))%24
start_mm = int(input("Starting Minute: "))%60
stop_hh = int(input("Stopping Hour: "))%24
stop_mm = int(input("Stopping Minute: "))%60
rate_hourly = float(input("Hourly Rate: "))
print("---")

# Convert minutes to hours
start_mm_in_hh = start_mm / 60
stop_mm_in_hh = stop_mm / 60

# Evaluate Total Hours Worked
total_hh = abs(((stop_hh + stop_mm_in_hh) - (start_hh + start_mm_in_hh))%24)

# Evaluate Pay
amount_pay = rate_hourly * total_hh

# Print Outputs
print(f"Worked {start_hh:02d}:{start_mm:2d} to {stop_hh:02d}:{stop_mm:02d}")
print(f"Total Hours: {total_hh:.2f}")
print(f"Payment: ${amount_pay:.2f}")