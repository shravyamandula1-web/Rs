s = input("Enter string: ")
result = ""
for ch in s:
    found = 0
    for r in result:
        if ch == r:
            found = 1
    if found == 0:
        result = result + ch
print("After removing duplicates:", result)