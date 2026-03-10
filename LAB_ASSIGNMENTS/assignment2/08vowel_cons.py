#  Write a program that prompts the user to input a character and 
# determine the character is vowel or consonant.
ch = input("Enter a character: ")

if ch in ('a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'):
    print("It is a vowel")
else:
    print("It is a consonant")