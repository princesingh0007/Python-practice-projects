#Encrypt

plain_text = input("enter your text you want to encrypt")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text +=key[index]

print(f"original message:{plain_text}")
print(f"cipher message:{cipher_text}")

cipher_text = input("enter the encoded message")
plain_text = ""
for letter in cipher_text:
    index = key.index(letter)
    plain_text +=chars[index]

print(f"cipher message:{cipher_text }")
print(f"original message:{plain_text}")

