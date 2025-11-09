def letter_cipher(message: str):
    result = ""
    for letter in message:
        if letter.islower():
            lett = ord(letter) - ord('a') 
            cipher = chr(ord("z") - lett)
            result += cipher    
            
        elif letter.isupper():
            lett = ord(letter) - ord("A")
            cipher = chr(ord("Z") - lett)
            result += cipher    
        else:
            result += letter
    return result

message = input("Give me message:")
with open("encrypt.txt", "w") as t:
    t.write(letter_cipher(message))

with open("encrypt.txt", "r") as t:
    print(letter_cipher(t.read()))
