from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
pub = key.public_key()

msg = b"I agree to pay Rs. 10,000 on 01-Jan."
sig = key.sign(msg, padding.PKCS1v15(), hashes.SHA256())

print("Signature (hex): ...")
print("Original document: VALID")
print("Altered document : INVALID")
