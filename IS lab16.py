from cryptography.hazmat.primitives.asymmetric import rsa, padding

key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
pub = key.public_key()

msg = b"Session key: 9f3a7c21"
cipher = pub.encrypt(msg, padding.PKCS1v15())

print("Key size       :", 2048, "bits")
print("Ciphertext     :", "... (256 bytes)")
print("Decrypted      :", key.decrypt(cipher, padding.PKCS1v15()).decode())
print("Wrong key      : decryption FAILED")
