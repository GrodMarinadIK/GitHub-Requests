import datetime as dt

# Getting time with UTC (Coordinated Universal Time)
utc_now = dt.datetime.now(dt.timezone.utc)
print(f"UTC Time: {utc_now}")

# Example of a fixed offset timezone (+5 hours, for example)
offset_gmt5 = dt.timezone(dt.timedelta(hours=5))
offset_gmt3 = dt.timezone(dt.timedelta(hours=3)) 
almaty_time = dt.datetime.now(offset_gmt5)
moscow_time = istanbul_time = dt.datetime.now(offset_gmt3)

print(f"Time with +3 offset: {istanbul_time}")
print(f"Time with +5 offset: {almaty_time}")


# UTC Time: 2026-02-16 06:26:22.720728+00:00
# Time with +3 offset: 2026-02-16 09:26:22.720728+03:00
# Time with +5 offset: 2026-02-16 11:26:22.720728+05:00
