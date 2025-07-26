def encrypt(message: str, shift: int) -> str:
    lower = 'abcdefghijklmnopqrstuvwxyz'
    upper = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    new_message = ''
    for i in message:
        if i in lower:
            letter_index = lower.index(i)
            new_index = (letter_index - shift) % len(lower)
            new_letter = lower[new_index]
            new_message += new_letter
        elif i in upper:
            letter_index = upper.index(i)
            new_index = (letter_index - shift) % len(upper)
            new_letter = upper[new_index]
            new_message += new_letter   
        else:
            new_message += i
    return new_message

print(encrypt('Uif rvjdl cspxo gpy kvnqt pwfs uif mbaz eph.', 1))