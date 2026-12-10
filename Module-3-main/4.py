def remove(s):
    n = int(input("Enter the index: "))
    a = ""
    for i in range(len(s)):
        if i != n:
            a += s[i]
    return a


string = input("Enter the string: ")
print(remove(string))
