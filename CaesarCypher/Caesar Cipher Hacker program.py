#Ceasar Cipher Hacker
message = "GUVF VF ZL FRPERG VASBEZNGVBA"
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

#loop through every possible key
for key in range(len(LETTERS)):
    translated = ""

    for symbol in message:
        if symbol in LETTERS:
            num = LETTERS.find(symbol)
            num = num-key

            #handle the wrap around edges
            if num<0:
                num = num+len(LETTERS)
            translated = translated+LETTERS[num]

        else:
            translated = translated + symbol

    print('Key #%s: %s' %(key, translated))