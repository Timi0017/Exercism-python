import string 
def rotate(text, key):
    lower = string.ascii_lowercase 
    upper = string.ascii_uppercase 
    cipher = []
    for i in range(len(text)):
        if text[i].isupper():
            start_index = upper.index(text[i])
            new_index = (start_index + key) % 26
            cipher.append(upper[new_index])
        elif text[i].islower():
            start_index = lower.index(text[i])
            new_index = (start_index + key) % 26
            cipher.append(lower[new_index])
        else:            
            cipher.append(text[i])
    return "".join(cipher)


"""1. Loop through each character in `text`.
2. Inside the loop, check whether the character is uppercase or lowercase.
3. For a matching letter, find its position in the alphabet and shift it by `key` steps.
4. Move to the next character and repeat.
5. Return the final result. """
