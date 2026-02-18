# These functions are always available without imports

# min() and max() find the lowest and highest values
nums = [5, 10, 25]
print(f"Min: {min(nums)}") # 5
print(f"Max: {max(nums)}") # 25

# abs() returns the absolute (positive) value
print(f"Absolute: {abs(-7.25)}") # 7.25

# pow(x, y) returns x to the power of y
print(f"Power: {pow(4, 3)}") # 64 (4*4*4)

# round() is handy for cleaning up those microsecond-style floats
print(f"Rounded: {round(3.14159, 2)}") # 3.14