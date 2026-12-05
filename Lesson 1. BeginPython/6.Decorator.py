from datetime import datetime

# Декоратор він обгорає фукнцію і її класиво декорує
def my_decorator(func): # Приймає вказівник на фукнцію - дану функцію буде декорувати
    def wrapper():
        print("-----------")
        func() # декорую функцію
        print("-----------")
    return wrapper # поверта вказіник на декоратор

@my_decorator
def hello_message():
    now = datetime.now()
    print('Україна - це класно і чудово '+ now.strftime("%d.%m.%Y %H:%M:%S"))

hello_message()