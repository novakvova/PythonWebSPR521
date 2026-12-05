# Лямбда - це аналог C# лямбда виразів
# Вказівник на аноміний метод - фукнція
square = lambda x: x*x # Лямбда вираз
print(square(5))

# def - створення функції
def my_sum(a,b,c):
    return a+b+c

print(my_sum(1,2,3))

# Масив об'єктів
students = [
    {'name': "Вова", 'grade': 18},
    {'name': "Юля", 'grade': 23},
    {'name': "Славік", 'grade': 16},
]

print("Список студентів: ", students)
sorted_students = sorted(students, key=lambda x: x['grade'])
print("Відсортовані стдуенти: ", sorted_students)
