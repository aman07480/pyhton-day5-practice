'''
Q1.Q1. Create a dictionary student with keys: "name", "rollno", "marks", "subject", and assign any 
values. Print all keys and values. 
code:
Student = {
    "name":"Aman",
    "rollno": 9,
    "marks":70,
    "subject":"python"
}
print(Student.items())
op:
dict_items([('name', 'Aman'), ('rollno', 9), ('marks', 70), ('subject', 'python')])

Q2.Access the value of "name" from your student dictionary using: - - 
Square brackets [] 
get() meth
code:
Student = {
    "name":"Aman",
    "rollno": 9,
    "marks":70,
    "subject":"python"
}
print(Student["name"])
print(Student.get("name"))
op:
Aman
Aman

Q3. Add a new key "college" to the dictionary and assign any value. Print the updated dictionary.
code:
Student = {
    "name":"Aman",
    "rollno": 9,
    "marks":70,
    "subject":"python"
}
Student.update({"college":"HAL"})
print(Student)
op:
{'name': 'Aman', 'rollno': 9, 'marks': 70, 'subject': 'python', 'college': 'HAL'}

Q4. Remove the "subject" key using: - - 
pop() method 
del keyword 
code:
Student = {
    "name":"Aman",
    "rollno": 9,
    "marks":70,
    "subject":"python"
}
Student.pop("subject")
print(Student)
op:
{'name': 'Aman', 'rollno': 9, 'marks': 70}

Q5. Create a dictionary with duplicate keys. Observe and explain the output. 
code:
Student = {
    "name":"Aman",
    "rollno": 9,
    "marks":70,
    "subject":"python",
    "rollno":12
}
print(Student)
op:
{'name': 'Aman', 'rollno': 12, 'marks': 70, 'subject': 'python'}

Q6. Write a program to: 
Create a dictionary from a list of tuples using dict() constructor. 
Example list: [("fruit", "apple"), ("color", "red"), ("price", 100)]
code:
tuplelist = [("fruit", "apple"), ("color", "red"), ("price", 100)]
B=dict(tuplelist)
print(B)
print(type(B))
op:
tuplelist = [("fruit", "apple"), ("color", "red"), ("price", 100)]
B=dict(tuplelist)
print(B)
print(type(B))

Q7. Copy the dictionary using: - - 
copy() method 
code:Student = {
    "name":"Aman",
    "rollno": 9,
    "marks":70,
    "subject":"python",
    "rollno":12
}
B =Student.copy()
print(B)
C =dict(Student)
print(C)
op:
{'name': 'Aman', 'rollno': 12, 'marks': 70, 'subject': 'python'}
{'name': 'Aman', 'rollno': 12, 'marks': 70, 'subject': 'python'}


Q8. Create a dictionary and use the popitem() method to remove the last item
code:
Student = {
    "name":"Aman",
    "rollno": 9,
    "marks":70,
    "subject":"python",
}
Student.popitem()
print(Student)
op:
{'name': 'Aman', 'rollno': 9, 'marks': 70}
'''
