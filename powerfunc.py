def powerfunc(base, exp):
    if exp < 0:
        raise ValueError("Exponent must be zero or larger")
    
    elif exp == 0:
        return 1
    
    else:
        return base*powerfunc(base,exp-1)
    
b = int(input("Enter your base: "))
e = int(input("Enter your exponent: "))

result = powerfunc(b, e)
print(result)
