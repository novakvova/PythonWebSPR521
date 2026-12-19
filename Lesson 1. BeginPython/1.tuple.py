print("Працюємо із кортежами :)")

myTuple = (12,45,8) #Кортеж - не змінний тип даних
print(myTuple)
# Можна звертатися по індексу до елементів - індексація з 0
print("Доступ до елементів кортежу")
print(myTuple[1])

try:
    myTuple[0]=24
except TypeError as e:
    print("Сталася халепа:",e)

print("Кількість елементів у кортежі:",len(myTuple))

for item in myTuple:
    print("Елементи кортежу:",item)

i=0
while i<len(myTuple):
    print(f"myTuple[{i}]={myTuple[i]}")
    i=i+1 # i++ немає в Python

