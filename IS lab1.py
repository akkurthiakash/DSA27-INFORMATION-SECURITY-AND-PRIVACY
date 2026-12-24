
import hashlib

# Confidentiality
users = ["alice", "admin"]
print("Confidentiality:", "Granted" if "alice" in users else "Denied")

# Integrity
data = "Hello"
h1 = hashlib.sha256(data.encode()).hexdigest()
h2 = hashlib.sha256("Hello".encode()).hexdigest()
print("Integrity:", h1 == h2)

# Availability
uptime = (43200 - 43) / 43200 * 100
print("Availability:", round(uptime, 3), "%")
