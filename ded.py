import random


count = 0
count1 = 0
stop = ""
stop1 = ''
print("----------------------------")
print("Напишите имя первого игрока ")
print("----------------------------")
print()

name = input()
print()
print("----------------------------")
print()
print("----------------------------")
print('Напишите имя второго игрока ')
print("----------------------------")
print()
name1 = input()
print("----------------------------")
print()
print()
loser = ""
loser1 = ""
while count <= 22 and "stop" not in stop:
    
    first = random.randint(6,13)
    print(f"Начинаю игру, ваше число: {first}")
    count += first
    stop = input("Хотите ли вы продолжить игру? Если нет напишите: stop ")
    if count > 21:
        print("Вы прогиграли")
        loser = "1"
        if "stop" in stop:
            print()
            print("Размечтался")
            break
    if "stop" in stop:
        print()
        print("Ход второго игрока")
        break

print()

while count1 <= 22 and "stop" not in stop1 and loser != "1":
    second = random.randint(6,13)
    print(f"Начинаю игру, ваше число: {second}")
    count1 += second
    stop1 = input("Хотите ли вы продолжить игру? Если нет напишите: stop ")
    if count1 > 21:
        print("вы прогиграли")
        print("Выиграл первый игрок")
        loser1 = '1'
        break
    
if count >= count1 and loser != "1":
    print()
    print(f"В нашей игре победил {name}")
elif count1 >= count and loser1 != "1":
    print()
    print(f"В нашей игре победил {name1}")