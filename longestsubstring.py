text = input("Enter String: ")
answer = ""
for start in range(len(text)):
    current = ""
    for end in range(start, len(text)):

        repeated = False

        for letter in current:
            if letter == text[end]:
                repeated = True
                break

        if repeated:
            break

        current += text[end]

    if len(current) > len(answer):
        answer = current
print("Longest Substring:", answer)
print("Substring Length:", len(answer))