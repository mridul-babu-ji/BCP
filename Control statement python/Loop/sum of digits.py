num = int(input("enter the number:"))
sum = 0
while num > 0:
    digits = num % 10
    sum = sum + digits
    num = num // 10
print("sum of digits : ", sum)