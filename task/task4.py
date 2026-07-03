# 1. Check Prime Number Using a Function
# Write a function named is_prime(num) that takes a number as an argument and returns True if it is prime; otherwise, return False.
# Then ask the user to enter a number and display whether it is prime or not.
# Example:
# Enter a number: 17

# 17 is a prime number.

            
# def prime_number(num):
#     if num <= 1:
#         print("Not prime")
#         return

#     count = 0

#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1

#     if count == 2:
#         print("Prime number")
#     else:
#         print("Not prime")

# prime_number(11)

# 2. Count Vowels in a String
# Write a function count_vowels(text) that accepts a string and returns the total number of vowels (a, e, i, o, u).
# Example:
# Enter a string: Programming

# Number of vowels = 3

# def count(vowel):
#     count=0
#     for ch in vowel.lower():
#         if ch in 'aeiou':
#             count+=1
#     return count
# vow=input("enter a string")
# print(count(vow))
    
# 3. Find the Largest Number in a List
# Write a function find_largest(numbers) that accepts a list of numbers and returns the largest number without using max().
# Example:
# Enter 5 numbers:
# 12
# 45
# 8
# 30
# 21

# def largest(numbers):
#     numbers.sort()
#     print("Largest number is:", numbers[-1])

# num = []

# print("Enter five numbers")
# for i in range(1, 6):
#     value = int(input(f"Enter number {i}: "))
#     num.append(value)

# largest(num)
    
# 4. Calculate Electricity Bill
# Write a function calculate_bill(units) that calculates the electricity bill based on the following rates:
# Units
# Rate
# First 100 units
# Rs. 5 per unit
# Next 100 units
# Rs. 8 per unit
# Above 200 units
# Rs. 10 per unit

# The function should return the total bill.
# Example:
# Enter units consumed: 250

# Total Bill = Rs. 1900


def factorial(num):
    if num==0:
        return 1
    else:
        return num*factorial(num-1)
    
valuez=int(input("enter a number"))
print(factorial(valuez))

