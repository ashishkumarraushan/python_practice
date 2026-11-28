#Check whether a character is an alphabet, digit or special character
character = input("Enter a character: ")

if len(character) == 1:
    if ('a' <= character <= 'z') or ('A' <= character <= 'Z'):
        print("Alphabet")
    elif '0' <= character <= '9':
        print("Digit")
    else:
        print("Special Character")
else:
    print("Invalid input")

#Check whether a character is an alphabet, digit or special character

character = input("Enter a character: ")

if len(character) == 1:
    if character.isalpha():
        print("Alphabet")
    elif character.isdigit():
        print("Digit")
    else:
        print("Special Character")
else:
    print("Please enter a single character")
