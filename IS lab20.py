roles = {
    "admin": ["read", "write", "delete", "manage_users"],
    "editor": ["read", "write"],
    "viewer": ["read"]
}

users = {
    "asha": "admin",
    "ravi": "editor",
    "meena": "viewer",
    "kumar": "editor"
}

tests = [("asha", "manage_users"), ("ravi", "write"),
         ("ravi", "delete"), ("meena", "write"),
         ("kumar", "write"), ("guest", "read")]

for u, a in tests:
    print(f"{u:<6} -> {a:<13}",
          "ALLOWED" if a in roles.get(users.get(u), []) else "DENIED")
