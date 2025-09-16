# 4) Display trigonometric table of sin, cos and tan

import math

print("Angle (deg)  sin      cos      tan")

for angle in range(0, 361, 30):
    radians = math.radians(angle)  
    sin_val = round(math.sin(radians), 4)
    cos_val = round(math.cos(radians), 4)
    try:
        tan_val = round(math.tan(radians), 4)
    except:
        tan_val = "undefined"
    print(f"{angle:10} {sin_val:7} {cos_val:7} {tan_val:9}")
