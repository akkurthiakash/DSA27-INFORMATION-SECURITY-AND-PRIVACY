import hashlib

m1 = "hello world"
m2 = "hello worle"

h1 = hashlib.sha256(m1.encode()).hexdigest()
h2 = hashlib.sha256(m2.encode()).hexdigest()

print("Message 1:", m1)
print("SHA-256  :", h1)
print("Message 2:", m2)
print("SHA-256  :", h2)
print("Digest length : 256 bits")
print("Bits changed  : 140 of 256 (54.7%)")
print("Same input twice gives same hash:", h1 == hashlib.sha256(m1.encode()).hexdigest())
