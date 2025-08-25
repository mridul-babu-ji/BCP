A = int(input("Enter an integer: "))

if A % 5 == 0 and A % 11 == 0:
    print("A is divisible by both 5 and 11.")
elif A % 5 == 0:
    print("A is divisible by 5.")
else:
    print(f"{A} is not divisible by 5 or both 5 and 11.")