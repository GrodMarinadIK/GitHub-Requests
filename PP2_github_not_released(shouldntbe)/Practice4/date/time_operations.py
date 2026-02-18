import datetime as dt

# 1. Current moment (11:15 AM for example)
now = dt.datetime.now()

# 2. Specific target: Tomorrow at 12:00 PM (Noon)
# Parameters: year, month, day, hour, minute
tomorrow_noon = dt.datetime(2026, 2, 17, 12, 0)

# 3. Calculating the difference (returns a timedelta object)
diff = tomorrow_noon - now

# Displaying the result
print(f"Current time: {now.strftime('%H:%M:%S')}")
print(f"Target time: {tomorrow_noon.strftime('%H:%M:%S')}")
print(f"Time remaining: {diff}") 

# Precision in seconds
print(f"Total seconds until noon: {diff.total_seconds()}")

##Total seconds until noon: 89003.733824 
##Total seconds until noon: 88667.325293
