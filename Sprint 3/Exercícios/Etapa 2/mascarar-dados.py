import hashlib

fraseHash = hashlib.sha1(input("Escreva algo: ").encode())

fraseHex = fraseHash.hexdigest()

print(fraseHex)