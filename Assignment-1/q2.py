# 2) Display time since epoch in hours and minutes

import time

seconds_since_epoch = time.time()

hours = int(seconds_since_epoch // 3600)
minutes = int((seconds_since_epoch % 3600) // 60)

print("Hours since epoch:", hours)
print("Minutes since last hour:", minutes)


