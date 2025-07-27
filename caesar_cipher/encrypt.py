def encrypt(message: str, shift: int) -> str:
    new_message = ''
    for i in message:
        if 'a' <= i <= 'z':
            new_letter = chr((ord(i) - ord('a') + shift) % 26 + ord('a'))
        elif 'A' <= i <= 'Z':
            new_letter = chr((ord(i) - ord('A') + shift) % 26 + ord('A'))
        else:
            new_letter = i
        new_message += new_letter
    return new_message

print(encrypt('The quick brown fox jumps over the lazy dog.', 1))