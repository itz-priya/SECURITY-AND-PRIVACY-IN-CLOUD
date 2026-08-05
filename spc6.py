from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import os

# 16-byte AES key
key = b'1234567890abcdef'

# Input image
input_file = "original_image.jpg"

# Output encrypted file
output_file = "encrypted_image.enc"

# Read image
with open(input_file, "rb") as file:
    image_data = file.read()

# Generate Initialization Vector (IV)
iv = os.urandom(16)

# Create AES cipher
cipher = AES.new(key, AES.MODE_CBC, iv)

# Encrypt image
encrypted_data = cipher.encrypt(pad(image_data, AES.block_size))

# Save encrypted image
with open(output_file, "wb") as file:
    file.write(iv)
    file.write(encrypted_data)

print("Image encrypted successfully.")
print("Encrypted image saved as:", output_file)