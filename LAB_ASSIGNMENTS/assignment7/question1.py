# ROT-13 key dictionary
key = {'a':'n', 'b':'o', 'c':'p', 'd':'q', 'e':'r', 'f':'s', 'g':'t', 'h':'u', 'i':'v', 
       'j':'w', 'k':'x', 'l':'y', 'm':'z', 'n':'a', 'o':'b','p':'c', 'q':'d', 'r':'e', 
       's':'f', 't':'g', 'u':'h', 'v':'i', 'w':'j', 'x':'k', 'y':'l', 'z':'m',
       'A':'N', 'B':'O', 'C':'P','D':'Q', 'E':'R','F':'S', 'G':'T', 'H':'U', 'I':'V', 
       'J':'W', 'K':'X', 'L':'Y', 'M':'Z', 'N':'A','O':'B', 'P':'C','Q':'D', 'R':'E', 
       'S':'F','T':'G','U':'H', 'V':'I', 'W':'J', 'X':'K', 'Y':'L', 'Z':'M'}

def rot13(text):
    """Encodes/decodes text using ROT-13 cipher."""
    result = ''.join([key.get(char, char) for char in text])
    return result

# Example secret message
secret_message = "Pnrfne pvcure? V zhpu cersre Pnrfne fnynq!"

# Decode the message
decoded_message = rot13(secret_message)
print("Decoded message:", decoded_message)

# Encode the message again (ROT-13 is symmetric)
encoded_message = rot13(decoded_message)
print("Encoded again:", encoded_message)