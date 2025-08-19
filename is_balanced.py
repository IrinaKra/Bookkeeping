def is_balanced(symbols: str) -> bool:
    balance = 0
    for symbol in symbols:
        if symbol == '(':
            balance += 1
        elif symbol == ')':
            balance -= 1
        if balance < 0:
            return False 
    return balance == 0
    
print(is_balanced('(())'))
print(is_balanced('())'))
print(is_balanced('(()'))
print(is_balanced(')())'))