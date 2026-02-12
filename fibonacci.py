def fib(n):
    """
    Recursively computes the nth Fibonacci number:
      F0 = 0, F1 = 1, Fn = F(n-1) + F(n-2)
    """
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)


def is_fib(val, a, b=1):
    """
    Recursively checks if 'val' appears in the Fibonacci sequence
    by generating values a, b, a+b, ... until >= val.
    """
    if a == val:
        return True
    if a > val:
        return False
    return is_fib(val, b, a + b)


def main():
    user_input = input("Enter mode and value: ").split()
    if len(user_input) != 2:
        print("Invalid input")
        return
    mode, raw = user_input
    try:
        num = int(raw)
    except ValueError:
        print("Invalid value")
        return

    if mode == "-i":
        # "-i" for ith Fibonacci number
        if num < 0:
            print(f"{num} is not a valid index")
        else:
            print(fib(num))
    elif mode == "-v":
        # "-v" to verify membership in the sequence
        if is_fib(num):
            print(f"{num} is in the sequence")
        else:
            print(f"{num} is not in the sequence")
    else:
        print("Invalid mode")

main()