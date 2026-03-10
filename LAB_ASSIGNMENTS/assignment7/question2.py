import string

def is_palindrome(phrase):
    # Remove punctuation and spaces, and convert to lowercase
    cleaned = ''.join(char.lower() for char in phrase if char.isalnum())
    # Check if the cleaned string is equal to its reverse
    return cleaned == cleaned[::-1]

# Example phrases
phrases = [
    "Go hanga salami I'm a lasagna hog.",
    "Was it a rat I saw?",
    "Step on no pets",
    "Sit on a potato pan, Otis",
    "Lisa Bonet ate no basil",
    "Satan, oscillate my metallic sonatas",
    "I roamed under it as a tired nude Maori",
    "Rise to vote sir",
    "Dammit, I'm mad!"
]

# Test all phrases
for phrase in phrases:
    result = "Palindrome" if is_palindrome(phrase) else "Not a palindrome"
    print(f"'{phrase}' --> {result}")