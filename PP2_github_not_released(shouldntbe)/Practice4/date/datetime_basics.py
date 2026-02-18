import datetime as dt # Using an alias to avoid "datetime.datetime" stuttering

# Now we use dt.datetime instead of datetime.datetime
now = dt.datetime.now()
print(f"Current Date and Time: {now}") # Year, month, day, time

# You can still access class attributes easily
print(f"Year: {now.year}") # Returns the year
print(f"Weekday: {now.strftime('%A')}") # Full weekday name

# Creating a specific date object
# Parameters: year, month, day
specific_date = dt.datetime(2020, 5, 17)
print(f"Created Date: {specific_date}")