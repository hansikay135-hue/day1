value = input("Enter Text or Number: ")
reverse = ""
for ch in value:
    reverse = ch + reverse
if value == reverse:
    print("Palindrome")
else:
    print("Not a Palindrome")