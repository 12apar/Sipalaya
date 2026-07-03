# Task:
# Get day name from user number input (1-7), where 1 = Sunday, 2 = Monday, ..., 7 = Saturday.

number=int(input("enter a number from 1 to 7\n"))
days={
    1:"Sunday",
    2:"Monday",
    3:"Tuesday",
    4:"Wednesday",
    5:"Thrusday",
    6:"Friday",
    7:"Saturday"
}
print(days.get(number,'Choose a valid number'))

# Task:
# Python program that creates a dictionary representing a student's grades in different subjects
# and then calculates the student's average grade

Grades={
    'Engilsh':1,
    'Nepali':2,
    'Science':3,
    'Math':4
}
average_grade=sum(Grades.values())/len(Grades)
print("avg_grade: ",average_grade)


# Given the dictionary person = {'name': 'sujan', 'age': 77, 'city': 'Kathmandu'}, 
# add a new key-value pair 'job': 'Developer' to the dictionary. 
# Then update the value of the 'name' key to 'Ram Bahadur' and 'age' to 45.


person = {'name': 'sujan', 'age': 77, 'city': 'Kathmandu'}
person.update({
    'job':"Developer"
})
print(person)
person.update({
    'name':"Ram Bahadur",
    "age":45
})
print(person)


# take three lists as input and returns a set of elements that are common to all three lists

# Example input: [1,2,3,4], [2,3,4,5], [3,4,5,6] → Output: {3, 4}

l1=[1,2,3,4]
l2=[2,3,4,5]
l3=[3,4,5,6]

l1=set(l1)
l2=set(l2)
l3=set(l3)

output=l1.intersection(l2).intersection(l3)

print(output)
