def vigenere(text, key, decrypt=False):
    result = ""
    for i, ch in enumerate(text):
        shift = ord(key[i % len(key)].upper()) - 65
        if decrypt:
            shift = -shift
        result += chr((ord(ch) - 65 + shift) % 26 + 65)
    return result

key = "LEMON"
plain = "ATTACKATDAWN"

cipher = vigenere(plain, key)
print("Key       :", key)
print("Plaintext :", plain)
print("Ciphertext:", cipher)
print("Decrypted :", vigenere(cipher, key, True))
