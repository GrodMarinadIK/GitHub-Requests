import datetime as dt

x = dt.datetime.now()

# The strftime() method formats date objects into readable strings
print(f"Full weekday name: {x.strftime('%A')}")  # e.g., Monday
print(f"Short month name: {x.strftime('%b')}")   # e.g., Feb
print(f"Day of month: {x.strftime('%d')}")        # 01-31
print(f"Year (full): {x.strftime('%Y')}")        # e.g., 2026

# Custom format: Day/Month/Year Hour:Minute
print(f"Custom format: {x.strftime('%d/%m/%Y %H:%M')}")