Anagram1 = input("Enter the word: ")
Anagram2 = input("Enter the anagram: ")

count = 0

for letter in Anagram1:
    if letter in Anagram2:
        count = count + 1

if count == len(Anagram1):
    print("Great!")
else:
    print("Not an anagram.")