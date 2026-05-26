s1 = input("Enter first string: ")
s2 = input("Enter second string: ")
if len(s1) != len(s2):
    print("Not Anagram")
else:
    count = 0
    for ch in s1:
        c1 = 0
        c2 = 0
        for i in s1:
            if i == ch:
                c1 += 1
        for j in s2:
            if j == ch:
                c2 += 1
        if c1 == c2:
            count += 1
    if count == len(s1):
        print("Anagram")
    else:
        print("Not Anagram")