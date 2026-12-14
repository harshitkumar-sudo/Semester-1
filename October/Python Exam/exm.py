units=int(input('enter uniots consumed'))
count=0
for i in range(1,units+1):
    if units<101:
        count+=5
    elif (units>100 and units<201):
        count+=7
    else:
        count+=10
print(count,'total bill is')