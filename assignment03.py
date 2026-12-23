def has_unique_characters(s):
    for i in range(len(s)):
        for j in range(i+1,len(s)):
            if s[i]==s[j]:
                print("False")
                return
    else:
        print("True")

s=input("Enter a string :")

has_unique_characters(s)

