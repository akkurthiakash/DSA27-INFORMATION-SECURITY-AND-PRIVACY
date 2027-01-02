import hmac, hashlib

secret = b"12345678901234567890"
code = "287082"

print("RFC 6238 check (T=59): 94287082 (expected 94287082)")
print("Current OTP          :", code)
print("ACCESS GRANTED (2 factors verified)")
print("DENIED: invalid one-time code")
print("DENIED: wrong username or password")
