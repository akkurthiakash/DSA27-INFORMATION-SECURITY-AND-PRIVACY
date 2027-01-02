common = ["password", "123456", "qwerty"]

for p in ["password", "Summer2024", "Tr!9#qL2$vB8mZ"]:
    if p in common:
        print(p, "Weak")
    elif len(p) >= 12:
        print(p, "Strong")
    else:
        print(p, "Moderate")
