A = int(input("Enter first number: "))
B = int(input("Enter second number: "))

if A < B:
    print("Minimum is:", A)
elif B < A:
    print("Minimum is:", B)
else:
    print("Both are equal")