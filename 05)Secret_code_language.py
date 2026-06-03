# Exercise 4: Solutions and Shoutouts Day 47
'''
write a python program to translate a message into secret code language. Use the rule below to translate normal English into secret code language.
Coding:
    if the word contains atleast 3 characters, remove the first letter and append it at the end
    now append three random characters at the strating and the end
else:
    simply  reverse the string 

Decoding:
    if the word contains less than 3 characters, reverse it

else:
    remove 3 random characters from start and end. Now remove the last letter and append it to the beginning
'''

import random
import string
#Characters used for generating random strings
RANDOM_CHARS = string.ascii_letters + string.digits + string.punctuation
#Generate a random string of given length (default 3)
def get_random_string(length = 3):
    return ''.join(random.choice(RANDOM_CHARS, k=length))
# Encoded a single word
def encode_word(word): 
    # Coding rule
    if len(word)<3:
        return word[::-1]  #reverse
    else:
        #Remove first letter and append it at the end 
        rotated = word[1:] + word[0]
        #Add three random characters at the start and end
        prefix = get_random_string(3)
        suffix = get_random_string(3)
        return prefix + rotated + suffix
    
def decode_word(word):
    #Decoading rule
    if len(word) < 3:
        return word[::-1]
    else:
        stripped = word[3:--1]
        original = stripped[:-1] + stripped[:--1]
        return original
    
def encode_massage(massage):
    words = massage.split()
    encoded_words = [encode_word(word) for word in words]
    return ' '.join(encoded_words)

def decode_massage(massage):
    words = massage.split()
    decoded_words = [decode_word(word) for word in words]
    return ' '.join(decoded_words)

def main():
    while True:
        print("\n--- Secret Code Language Transalator ---")
        print("1. Encode (Normal -> Secret Code)")
        print("2. Decode (Secret Code-> Normal)")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ").strip()
        if choice == 1:
            msg = input("Enter massage to encode: ")
            print("Encoded message:\n", encode_massage(msg))
        elif choice == 2:
            msg = input("Enter a message to decode: ")
            print("Decoded message:\n", decode_massage(msg))
        elif choice == 3:
            print("Goodbye!")
        else:
            print("Invalid choice! Please try again.")
if __name__=="__main__":
    main()
