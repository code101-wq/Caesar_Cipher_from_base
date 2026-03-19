#Reverse Cipher
print("Enter message to encrypt")
message = input()
#message = "Three can keep a secret, if two of them are dead."
translated = ""
i=len(message) - 1
while i>=0:
    translated = translated + message[i]
    i = i-1
print("The encrypted message is: ")
print(translated)