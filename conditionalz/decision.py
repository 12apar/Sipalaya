pos=0
neg=0
zer=0
for i in range(1,10):
    num=int(input(f"Enter a number {i}\n"))
    if num>0:
        pos+=1
    elif num<0:
        neg+=1
    else:
        zer+=1
print(f"The positive number are {pos}\n the negetive are {neg}\n the zeros are {zer}")