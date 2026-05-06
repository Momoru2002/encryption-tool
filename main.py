from cryptography.fernet import Fernet
key = Fernet.generate_key()
cipher = Fernet(key)
msg = input("Message: ").encode()
enc = cipher.encrypt(msg)
print(enc)
print(cipher.decrypt(enc))
