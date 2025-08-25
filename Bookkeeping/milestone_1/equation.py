#eq = '5x^2 +2x +    (-10) =  0'
equation = input().replace(" ", "").split('=')[0]            # delete spaces and part after '='
a = int(equation.split('x')[0].strip('()'))                  # split into a list using 'x' as the separator; take the 1st part of the list; remove all characters except the minus sign (if exists) and the digits 
b = int(equation.split('x')[1].split('+')[-1].strip('()'))   # split into a list using 'x' as the separator; take the 2nd part of the list; split using '+', take the last element; remove all characters    
c = int(equation.split('x')[2].strip('+()'))                 # split into a list using 'x' as the separator; take the 3rd part of the list; remove all characters
x = (-b + ((b**2 - 4 * a * c))**0.5) / (2 * a)        
x2 = (-b - ((b**2 - 4 * a * c) ** 0.5)) / (2 * a)
x = int(x)                              
x2 = int(x2)                                                 # convert to int because the example answer in the task is an integer
print(x, x2)