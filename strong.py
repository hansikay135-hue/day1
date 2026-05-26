n = int(input("Enter Number: "))
original = n
total = 0
while n > 0:
    digit = n % 10
    factorial = 1
    count = 1
    while count <= digit:
        factorial = factorial * count
        count += 1

    total = total + factorial
    n = n // 10
if total == original:
    print(original, "is a Strong Number")
else:
    print(original, "is not a Strong Number")