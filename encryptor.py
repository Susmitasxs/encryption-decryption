import os
KEY_FILE="secret.key"


def generate_key():
    key= input("Enter any secret key: " )
    with open(KEY_FILE, "w") as file:
        file.write(key)

    print("\nSecret key Saved Successfully")


def load_key():
    if not os.path.exists(KEY_FILE):
     print("\n No key found")
     print("Generate the key first")
  

     with open(KEY_FILE, "r") as file:
         return file.read()


def xor_data(data, key):
    result=bytearray()
    key_bytes=key.encode()
    
    for i in range(len(data)):  
        result.append(data[i] ^ key_bytes[i%len(key_bytes)])  
    return result

def encrypt_file(filename):
    key = load_key()

    if key is None:
        return

    try:

        with open(filename, "rb") as file:
            data = file.read()

        encrypted = xor_data(data, key)

        with open(filename, "wb") as file:
            file.write(encrypted)

        print("\nFile Encrypted Successfully!")

    except FileNotFoundError:
        print("File not found.")


    
def decrypt_file(filename):

    key = load_key()

    if key is None:
        return

    try:

        with open(filename, "rb") as file:
            data = file.read()

        decrypted = xor_data(data, key)

        with open(filename, "wb") as file:
            file.write(decrypted)

        print("\nFile Decrypted Successfully!")

    except FileNotFoundError:
        print("File not found.")    









while True:

    print("\n SIMPLE FILE ENCRYPTION")
    print("1. Generate Secret Key")
    print("2.Encrypt File")
    print("3.Decrypt File")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        file = input("Enter filename: ")
        generate_key()

    elif choice == "2":
        file = input("Enter filename: ")
        encrypt_file(file)
    
    elif choice == "3":
        file = input("Enter filename: ")
        decrypt_file(file)


    elif choice == "4":
        break

    else:
        print("Invalid Choice")