# Працюємо з генераторами

# Фукція вертає масив
def getArray():
    return [1,2,3]

print("Повертаємо масив чисел ", getArray())

# yield - для генератора - цікаво чи таке є в С#
# Використовується для реалізації інтерфейсу IEnumerable
# для циклу foreach

def get_yield_numbers():
    yield 1
    yield 2
    yield 3
# не дозволено для генератора
# print("yield" + get_yield_numbers())

for item in get_yield_numbers():
    print(item, end="\t")