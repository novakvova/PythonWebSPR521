
class Car:
    def drive(this):
        print("Більше газу. Менша ям.")

car = Car()
car.drive()

class MiniPig:
    def speak(self):
        print("Голосом міні ...")

mini = MiniPig()
mini.speak()

class Dog(MiniPig):
    def speak(self):
        print("Гав, гав, міні ...")

dog = Dog()
dog.speak()

myFriends = [MiniPig(), Dog()]
print("Список об'єктів:")
for f in myFriends:
    f.speak()

# Передача об'єкта в фукнцію
def talk(obj):
    obj.speak()

talk(MiniPig())
talk(Dog())