#Check whether a character is a vowel or consonant.
character = input("enter a character").lower()

vowels = ['a', 'e', 'i', 'o', 'u']

if character in vowels:
    print("Vowel")
else:
    print("Consonant")
