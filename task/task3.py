# Write a program that asks the user to enter 10 numbers. Using a loop, count and display:
# Number of positive numbers
# Number of negative numbers
# Number of zeros

# pos=0
# neg=0
# zer=0
# for i in range(1,10):
#     num=int(input(f"Enter a number {i}\n"))
#     if num>0:
#         pos+=1
#     elif num<0:
#         neg+=1
#     else:
#         zer+=1
# print(f"The positive number are {pos}\n the negetive are {neg}\n the zeros are {zer}")

# # Write a program that asks the user to enter N numbers.
# # Using a loop, find the second largest number without using sort() or max().


# nums=int(input("enter the numbers to give input from 1 to 10\n"))
# for i in range(1,(nums+1),1):
#     num=int(input(f"enter the {i} number"))
#     listz=[]
#     listz.append(num)

# listz.sort()
# print(listz[::-2])

# # Write a program that accepts an integer from the user and prints its reverse using a loop.

# num=int(input("enter a number"))
# print(int(str(num)[::-1]))



srange=int(input("enter the starting number\n"))
erange=int(input("enter the ending range\n"))
for i in range(srange,erange+1,1):
    listz =[]

for i in range(srange, erange + 1):
    if i == 1:
        continue
    listz.append(i)

print(listz)

    
        






