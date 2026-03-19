import random

dt = 'да'
while dt != 'нет':
    print('выберите уровень сложности: легкий, средний, сложный')
    a = input().lower()
    dt = ''
    if a != 'легкий' or a != "средний" or a != 'сложный':
        while a != 'легкий' and a != "средний" and a != 'сложный':
            if a == 'легкий' or a == "средний" or a == 'сложный':
                break
            else:
                print('введите правильное слово')
                a = input().lower()

    if a == 'легкий':
        ch = 0
        while True:
            try:
                otv = int(input('Введите число от 1 до 50:'))
                break
            except ValueError:
                print('Введите только цифры')
        r = random.randint(1, 50)
        while True:
            ch += 1
            if ch == 10:
                print("Попытки закончились, загадываемое число:", r)
                break
            if otv == r:
                print('Правильно! Количесвто попыток:', ch)
                break
            if otv > r:
                print("Меньше")
                while True:
                    try:
                        otv = int(input('Введите число:'))
                        break
                    except ValueError:
                        print('Введите только цифры')
            elif otv < r:
                print("Больше")
                while True:
                    try:
                        otv = int(input('Введите число:'))
                        break
                    except ValueError:
                        print('Введите только цифры')
        print('Хотите сыграть еще раз? (да/нет)')
        dt = input()
        while True:
            if dt == 'нет' or dt == 'да':
                break
            else:
                print('Введите только да или нет')
                dt = input()

    if a == 'средний':
        ch = 0
        while True:
            try:
                otv = int(input('Введите число от 1 до 100:'))
                break
            except ValueError:
                print('Введите только цифры')
        r = random.randint(1, 100)
        while True:
            ch += 1
            if ch == 7:
                print("Попытки закончились, загадываемоме число:", r)
                break
            if otv == r:
                print('Правильно! Количесвто попыток:', ch)
                break
            if otv > r:
                print("Меньше")
                while True:
                    try:
                        otv = int(input('Введите число от 1 до 100:'))
                        break
                    except ValueError:
                        print('Введите только цифры')
            elif otv < r:
                print("Больше")
                while True:
                    try:
                        otv = int(input('Введите число:'))
                        break
                    except ValueError:
                        print('Введите только цифры')
        print('Хотите сыграть еще раз? (да/нет)')
        dt = input()
        while True:
            if dt == 'нет' or dt == 'да':
                break
            else:
                print('Введите только да или нет')
                dt = input()
    if a == 'сложный':
        ch = 0
        while True:
            try:
                otv = int(input('Введите число от 1 до 500:'))
                break
            except ValueError:
                print('Введите только цифры')
        r = random.randint(1, 500)
        while True:
            ch += 1
            if ch == 5:
                print("Попытки закончились, загадываемое счисло:", r)
                break
            if otv == r:
                print('Правильно! Количество опыток:', ch)
                break
            if otv > r:
                print("Меньше")
                while True:
                    try:
                        otv = int(input('Введите число:'))
                        break
                    except ValueError:
                        print('Введите только цифры')
            elif otv < r:
                print("Больше")
                while True:
                    try:
                        otv = int(input('Введите число:'))
                        break
                    except ValueError:
                        print('Введите только цифры')
        print('Хотите сыграть еще раз? (да/нет)')
        dt = input()
        while True:
            if dt == 'нет' or dt == 'да':
                break
            else:
                print('Введите только да или нет')
                dt = input()
