print("Працюємо із словниками :)")
# Це як в C# словники ключ - значення. Ключ має бути унікальний

student = {
    "name": "Іван Махно",
    "age": 21,
    "grade": 95
}

print(student)

print(student['name'])
print(student.get("name"))

#додати елемент в словник
student['email']="ivan@gmail.com"
print(student)

#видалення по ключу
del student['grade']
print(student)

#перебіг елементів
for key in student:
    print(f"{key}: {student[key]}")