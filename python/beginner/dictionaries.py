student = {
    "name": "John Doe",
    "age": 20,
    "grade": "A"
}

print(student["name"])  # Output: John Doe
print(student.get("age","Not found"))  # Output: 20
print(student.get("email","Not found"))  # Output: Not found
student.update({"name": "Jane Doe", "email": "jane.doe@example.com"})
print(student)  # Output: {'name': 'Jane Doe', 'age': 20, 'grade': 'A', 'email': 'jane.doe@example.com'}
del student["grade"]
print(student)  # Output: {'name': 'Jane Doe', 'age': 20, 'email': 'jane.doe@example.com'}
print(len(student))  # Output: 3

for key in student:
    print(key, student[key])
