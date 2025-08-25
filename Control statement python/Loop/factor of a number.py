num = int(input("Enter a +ve number: "))
i = 1
print("Factors of number are:")
while i <= num:
    if num % i == 0:
        print(i)
    i += 1
print("End of factors.")