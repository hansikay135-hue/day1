first = input("Enter First Word: ")
second = input("Enter Second Word: ")

a = sorted(first.lower())
b = sorted(second.lower())

if a == b:
    print("Both are Anagrams")
else:
    print("Both are not Anagrams")