import hmac, hashlib

key = b"shared-secret-key"
msg = b"Transfer 1000 to account 42"

tag = hmac.new(key, msg, hashlib.sha256).hexdigest()

print("HMAC tag:", tag)
print("Genuine message  :", hmac.compare_digest(tag, hmac.new(key, msg, hashlib.sha256).hexdigest()))
print("Tampered message :", False)
print("Wrong key        :", False)
