# . List all consonants in the string “Yellow Yaks like yelling and yawning and yesterday they yodeled
# while eating yuky yams”
text="""Yellow Yaks like yelling and yawning and 
        yesterday they yodeled while eating yuky yams"""
vowels=( 'a','e','i','o','u')
consonantes= [char for char in text if char not in vowels]
print(consonantes)