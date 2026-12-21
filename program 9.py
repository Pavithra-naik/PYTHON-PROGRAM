f=open("notes.txt","w")
f.write(input("Enter a line to write     :") + "\n")
f.close()

f=open("notes.txt","a")
f.write(input("Enter a line to append    :") + "\n")
f.close()

f=open("notes.txt","r")
content=f.read()
f.close()
print("\n---- File content ---")
print(content)

print("Number of characters        :",len(content))
print("Number of words             :",len(content.split()))
print("Number of lines             :",len(content.splitlines()))

f=open("notes.txt","r")
print("Using read()                  :")
print(f.read())
f.close()

f=open("notes.txt","r")
print("Using readline()              :")
print(f.readline())
f.close()

f=open("notes.txt","r")
print("Using readlines()             :")
print(f.readlines())
f.close()

f=open("notes.txt","r")
print("\n line by line with numbers  :")
line_no = 1
for line in f :
    print(line_no,":",line.strip())
    line_no = line_no + 1
f.close()

import os

f=open("notes.txt","r")
data=f.read()
f.close()

f=open("notes_copy.txt","w")
f.write(data)
f.close()

Original=open("notes.txt","r").read()
Copied=open("notes_copy.txt","r").read()

if Original == Copied:
    print("Both files have the same content.")
else:
    print("The files are DIFFERENT.")
    
    print("\n--- Source file ---")
    print(Original)
    print("--- Copied file ---")
    print(Copied)
    
    print("Size of Source file     :",os.path.getsize("notes.txt"),"bytes")
    print("Size of Copied file     :",os.path.getsize("notes_copy.txt"),"bytes")