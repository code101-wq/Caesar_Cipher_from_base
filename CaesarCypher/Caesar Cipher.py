#Ceasar Cipher
import pyperclip

#message to be encrypted/decrypted
message = "A*B+C"

#encryption or decryption key
key = 13

#tells the program to encrypt or to decrypt
mode = 'encrypt'

#Every possible word to be encrypted
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

translated = ""

#capitalize the string in message
message = message.upper()

#encryption or decryption code
for symbol in message:
    if symbol in LETTERS:
        #get the encrypted(or decrypted) number for this symbol
        num = LETTERS.find(symbol) #get the number of the symbol
        if mode == 'encrypt':
            num = num + key
        elif mode == 'decrypt':
            num = num-key

        #handle cases where num is larger than the length of Letters or less than 0
        if num >= len(LETTERS):
            num = num-len(LETTERS)
        elif num<0:
            num = num + len(LETTERS)

        #add encrypted/decrypted message to trsnslated
        translated = translated+LETTERS[num]

    else:
        #add the symbol without encrypting or decrypting it
        translated = translated+symbol
#Print the encrypted or decrypted string
print(translated)

#copy the encrypted string to the clipboard
pyperclip.copy(translated)




