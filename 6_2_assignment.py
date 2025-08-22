"""
Write a decorator that ensures a function is only called by users with a specific role. 
Each function should have an user_type with a string type in kwargs. 
Example:
"""

from functools import wraps

def is_admin(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if kwargs.get("user_type") != "admin":
            raise ValueError("Permission denied")
        return func(*args, **kwargs)
    return wrapper

@is_admin
def show_customer_receipt(user_type: str):
    print("Function pass as it should be")

# show_customer_receipt(user_type='user')
# -> ValueError: Permission denied

# show_customer_receipt(user_type='admin')
# -> Function pass as it should be


"""
Write a decorator that wraps a function in a try-except block and prints an error if any type of error has happened. 
Example:
"""

def catch_errors(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError as error:
            missing = error.args[0]
            print(f"Found 1 error during execution of your function: KeyError no such key as {missing}")
        except Exception as error:
            print(f"Found 1 error during execution of your function: {error}")
    return wrapper

@catch_errors
def some_function_with_risky_operation(data):
    print(data['key'])

# some_function_with_risky_operation({'foo': 'bar'})
# -> Found 1 error during execution of your function: KeyError no such key as key

# some_function_with_risky_operation({'key': 'bar'})
# -> bar

# some_function_with_risky_operation(10)
# -> Found 1 error during execution of your function: 'int' object is not subscriptable


"""
Optional: Create a decorator that will check types. 
It should take a function with arguments and validate inputs with annotations. 
It should work for all possible functions. Don`t forget to check the return type as well
Example:
"""

def check_types(func):
    anns = func.__annotations__     # read the function's type annotations 
    pos_names = func.__code__.co_varnames[:func.__code__.co_argcount]    # get the names of positional parameters in declaration order
    @wraps(func)
    def wrapper(*args, **kwargs):
        values = dict(zip(pos_names, args))   # bind positional args to their parameter names (a, b, ...)
        values.update(kwargs)                 # overlay keyword args
        for name, expected in anns.items():
            if name == "return":
                continue     
            if name in values and not isinstance(values[name], expected):    # isinstance(values[name], expected) validates the type of provided value
                raise TypeError(f"Argument {name} must be {expected.__name__}, not {type(values[name]).__name__}")
        result = func(*args, **kwargs)
        if "return" in anns:    
            ret = anns["return"]
            if not isinstance(result, ret):
                raise TypeError(f"Return value must be {ret.__name__}, not {type(result).__name__}")        
        return result    
    return wrapper


@check_types
def add(a: int, b: int) -> int:
    return a + b

@check_types
def greet(name: str, punctuation: str = "!") -> str:
    return name + punctuation

# print(add(1, 2))
# -> 3

# print(add("1", "2"))
# -> TypeError: Argument b must be int, not str

# print(greet(name = "Anna", punctuation = "?"))
# -> Anna?

# print(greet(name = 10, punctuation = 20))
# -> TypeError: Argument name must be str, not int


"""
Optional: Create a function that caches the result of a function, 
so that if it is called with the same argument multiple times, 
it returns the cached result first instead of re-executing the function.
"""

def cached(func):
    cache = {}
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))  
        if key in cache:
            return cache[key]
        result = func(*args, **kwargs)
        cache[key] = result
        return result
    return wrapper

@cached
def check(x, y = 1):
    print("first run")   
    return x ** 2 + y

# print(check(3))       
# print(check(3)) 
# -> first run
# -> 10
# -> 10

# print(check(3, y = 2)) 
# print(check(3, y = 2)) 
# -> first run
# -> 11
# -> 11


"""
Optional: Write a decorator that adds a rate-limiter to a function, 
so that it can only be called a certain amount of times per minute
"""

from time import time

def rate_limit(calls_per_minute: int):
    period = 60.0
    def deco(fn):
        window_start = 0.0
        count = 0
        @wraps(fn)
        def wrapper(*args, **kwargs):
            nonlocal window_start, count
            now = time()
            if now - window_start >= period:
                window_start = now
                count = 0
            if count >= calls_per_minute:
                raise RuntimeError("Rate limit exceeded")
            count += 1
            return fn(*args, **kwargs)
        return wrapper
    return deco

@rate_limit(5) 
def ping():
    return "pong"

# for i in range(6):
#    print(i, ping())
# -> RuntimeError: Rate limit exceeded

# for i in range(5):
#    print(i, ping())
# -> 0 pong
# -> 1 pong
# -> 2 pong
# -> 3 pong
# -> 4 pong 