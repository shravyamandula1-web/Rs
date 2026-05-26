s = input("Enter string: ")
longest = ""
for i in range(len(s)):
    temp = ""
    for j in range(i, len(s)):
        found = 0
        for ch in temp:
            if ch == s[j]:
                found = 1
        if found == 1:
            break
        temp = temp + s[j]
    if len(temp) > len(longest):
        longest = temp
print("Longest substring:", longest)
print("Length:", len(longest))