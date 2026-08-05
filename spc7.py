from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import os

# AES encryption key - 16 bytes
key = b'1234567890abcdef'

# Simulated image data
image_data = b"This is sample image data for AES encryption"

# Generate random Initialization Vector
iv = os.urandom(16)

# Create AES cipher
cipher = AES.new(key, AES.MODE_CBC, iv)

# Encrypt the simulated image data
encrypted_data = cipher.encrypt(
    pad(image_data, AES.block_size)
)

# Save encrypted data
with open("encrypted_image.enc", "wb") as file:
    file.write(iv)
    file.write(encrypted_data)

print("Image encrypted successfully.")
print("Encrypted image saved as: encrypted_image.enc")