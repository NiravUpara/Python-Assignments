# 9) Convert string "Hello$World" into Base64

import base64

# Original string
original_string = "Hello$World"

# Convert string to bytes
string_bytes = original_string.encode()

# Encode bytes to Base64
base64_bytes = base64.b64encode(string_bytes)

# Convert Base64 bytes back to string
base64_string = base64_bytes.decode()

print("Base64 Encoded String:", base64_string)
