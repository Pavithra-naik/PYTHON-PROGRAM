s=input("Enter a string:")
a=input("Eneter a character to count                     :")
b=input("Enter a substring to count                      :")
c=input("Enter a word which has to be replaced           :")
d=input("Enter a word to replace with specified word     :")

print("The number of times the character appears in the string is:",s.count(a))
print("The number of times the substring appears in the string is:",s.count(b))
print("The string after replacing '", c, "' with '", d, "' is  :",s.replace(c,d))
print("By splitting the sentence into words :",s.split())
print("Joining the words using a hyphen:",'-'.join(s.split()))
print("The sentence in title case is:",s.title())





