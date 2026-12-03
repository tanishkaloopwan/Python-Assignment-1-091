a = int(input("Dividend: "))
b = int(input("Divisor: "))
if b != 0:
    print("Quotient =", a // b)
    print("Remainder =", a % b)
else:
    print("Division by zero is not allowed.")
