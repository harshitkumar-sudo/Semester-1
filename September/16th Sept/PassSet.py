sen=input("Create a Strong Password: ")

uprcase=0
lwrcase=0
dgt=0
spcl=0

for ch in sen:
    ascii_value=ord(ch)
    if ascii_value>=65 and ascii_value<=90:
        uprcase+=1
    elif ascii_value>=97 and ascii_value<=122:
        lwrcase+=1
    elif ascii_value>=48 and ascii_value<=57:
        dgt+=1
    else:
        spcl+=1

print("Uppercase letters:", uprcase)
print("Lowercase letters:", lwrcase)
print("Digits:", dgt)
print("Special characters:", spcl)
