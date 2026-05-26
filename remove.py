word = input("Enter String: ")
new_word = ""
index = 0
while index < len(word):
    exists = False
    for item in new_word:
        if item == word[index]:
            exists = True
            break
    if exists == False:
        new_word = new_word + word[index]
    index += 1
print("String After Removing Duplicates:", new_word)