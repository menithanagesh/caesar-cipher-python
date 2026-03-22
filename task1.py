# Caesar Cipher Encryption and Decryption Program

def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():   # check if character is a letter

            if char.isupper():
                result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))

            else:
                result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))

        else:
            result += char   # keep spaces and symbols unchanged

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


# Main program
print("----- Caesar Cipher Tool -----")

message = input("Enter the message: ")
shift = int(input("Enter shift value: "))

encrypted_text = encrypt(message, shift)
print("Encrypted message:", encrypted_text)

decrypted_text = decrypt(encrypted_text, shift)
print("Decrypted message:", decrypted_text)