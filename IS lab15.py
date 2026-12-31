
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

key = AESGCM.generate_key(bit_length=256)
aes = AESGCM(key)
nonce = os.urandom(12)

msg = b"Confidential quarterly report"
cipher = aes.encrypt(nonce, msg, None)

print("Key size        :", 256, "bits")
print("Ciphertext+tag  :", len(cipher), "bytes")
print("Decrypted       :", aes.decrypt(nonce, cipher, None).decode())

bad = bytearray(cipher)
bad[0] ^= 1

try:
    aes.decrypt(nonce, bytes(bad), None)
except InvalidTag:
    print("Tampered data   : REJECTED (authentication tag invalid)")
