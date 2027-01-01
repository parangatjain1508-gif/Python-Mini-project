str=input("Enter string :")

vowels=0
consonants=0

for ch in str:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowels=vowels+1
        else:
            consonants=consonants+1

print("Vowels=",vowels)
print("Consonants=",consonants)