names = ["Amit", "Garai", "Ajit", "Ankush", "Nehal"]

search = input("Enter name to search: ")

found = False

for name in names:
    if name == search:
        found = True
        break

if found:
    print("Name exists in the list")
else:
    print("Name does not exist in the list")