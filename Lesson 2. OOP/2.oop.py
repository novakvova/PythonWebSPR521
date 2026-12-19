class Student:
    # Конструктор класу
    def __init__(self, name):
        self.name = name # Специфікатор доступу у нас іде public
        self._age = 18 # Зробимо метод захищеним
        self.__friends = "Мальвіна"
    def getFriends(self):
        return self.__friends

    def __str__(self):
        return f"{self.name} is {self.getFriends()}"

semen = Student("Махно Петро")
print(semen.name)
# print(semen._age) # Помилки не має, захищений
# print(semen.__friends) # Буде помилка, бо доступу немає
print(semen.getFriends()) # Буде помилка, бо доступу немає
print(semen._Student__friends)

print(semen) # Викликаю метод ToString()