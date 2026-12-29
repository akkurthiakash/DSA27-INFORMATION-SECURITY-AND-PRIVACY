def caesar(text, key):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch)-base+key)%26+base)
        else:
            result += ch
    return result

text = "Attack at Dawn"
cipher = caesar(text, 3)

print("Encrypted:", cipher)
print("Decrypted:", caesar(cipher, -3))

for k in range(1, 26):
    print(k, caesar(cipher, -k))
