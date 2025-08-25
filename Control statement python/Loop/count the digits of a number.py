num = int(input("Enter a number: "))
digits = len(str(num))
print("The number of digits in", num, "is", digits)

# Loop/count the digits of a number.py
num = int(input("Enter a number: "))
dig = 0
while num > 0:
    num //= 10
    dig += 1
print("The number of digits is:", dig)
