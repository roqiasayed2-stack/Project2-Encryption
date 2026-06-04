text = input("Enter text: ")
encrypted = ""
for char in text:
    encrypted += chr(ord(char) + 1)
    print("Encrypted text:", encrypted)

    decrypted = ""
    for char in encrypted:
        decrypted += chr(ord(char) - 1)
        print("Decrypted text:", decrypted)