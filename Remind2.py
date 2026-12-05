alphabet = "abcdefghijklmnopqrstuvwxyz"

def encrypt(text, shift):
    result = ""
    for char in text:
        if char in alphabet:
            index = (alphabet.index(char) + shift) % 26
            result += alphabet[index]
        else:
            result += char
    return result


def decrypt(text, shift):
    result = ""
    for char in text:
        if char in alphabet:
            index = (alphabet.index(char) - shift) % 26
            result += alphabet[index]
        else:
            result += char
    return result

def choice():
    print("Choose an option:")
    print("1. Encrypt")
    print("2. Decrypt")
    option = input("Enter your choice (1 or 2): ")
    return option

option = choice()
if option == "1":
    text = input("Enter text to encrypt: ")
    num = int(input("Enter shift number: "))
    encrypted_text = encrypt(text, num)
    print("Encrypted text:", encrypted_text)
elif option == "2":
    text = input("Enter text to decrypt: ")
    num = int(input("Enter shift number: "))
    decrypted_text = decrypt(text, num)
    print("Decrypted text:", decrypted_text)

# print("Encrypted text:", encrypted_text)
# print("Decrypted text:", decrypted_text)