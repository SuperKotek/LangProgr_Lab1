menu = 18
while (menu != 0):
    print("Выберите задачу: ")
    print("[1] Задача №1  [2] Задача №2  [3] Задача №3")
    print("[4] Задача №4  [5] Задача №5  [6] Задача №6")
    print("[7] Задача №7  [8] Задача №8  [9] Задача №9")
    print("[0] Выход из программы")
    menu = int(input())
    if (menu == 1):
        # Задача 1
        answ = 9**19 - int(float(9**19))
        print(f'Результат Задачи 1: {answ}')
    elif (menu == 2):
        # Задача 2
        x = int(input("Введите число: "))
        y = int(input("Введите число: "))
        print(f'Результат Задачи 2: {x+y}')
    elif (menu == 3):
        # Задача 3
        st1 = int(input("Введите 1-ю сторону: "))
        st2 = int(input("Введите 2-ю сторону: "))
        st3 = int(input("Введите 3-ю сторону: "))
        p = float(st1+st2+st3)/2
        S = (p*(p-st1)*(p-st2)*(p-st3))**0.5
        print(f'Результат Задачи 3: {S}')
    elif (menu == 4):
        # Задача 4
        value = int(input("Введите число: "))
        if ((value > -15 and value <= 12) or (value > 14 and value < 17) or (value >= 19)):
            print(f'Результат Задачи 4: {True}')
        else:
            print(f'Результат Задачи 4: {False}')
    elif (menu == 5):
        # Задача 5
        def calc(num1, num2, oper):
            if (oper == "+"):
                return num1+num2
            elif (oper == "-"):
                return num1-num2
            elif (oper == "*"):
                return num1*num2
            elif (oper == "/"):
                if (num2 != 0):
                    return num1/num2
                else:
                    return "del0"
            elif (oper == "%"):
                if (num2 != 0):
                    return num1%num2
                else:
                    return "del0"
            elif (oper == "**"):
                return num1**num2
            elif (oper == "//"):
                if (num2 != 0):
                    return num1//num2
                else:
                    return "del0"
            else:
                return "error"

        x = int(input("Введите 1-e число: "))
        y = int(input("Введите 2-e число: "))
        z = input("Введите оператор: ")
        res = calc(x, y, z)
        if (res == "error"):
            print(f'Результат Задачи 5: {"Ошибка ввода оператора"}')
        elif (res == "del0"):
            print(f'Результат Задачи 5: {"Ошибка деления на 0"}')
        else:
            print(f'Результат Задачи 5: {res}')
    elif (menu == 6):
        # Задача 6
        v1 = int(input("Введите 1-e число: "))
        v2 = int(input("Введите 2-e число: "))
        v3 = int(input("Введите 3-e число: "))
        val = list([v1, v2, v3])
        res = sorted(val)
        print(f'Результат Задачи 6: {res[2], res[0], res[1]}')
    elif (menu == 7):
        # Задача 7
        ticket = input("Введите номер билета: ")
        sum1 = int(ticket[0])+int(ticket[1])+int(ticket[2])
        sum2 = int(ticket[3])+int(ticket[4])+int(ticket[5])
        if (sum1 == sum2):
            print(f'Результат Задачи 7: {"Счастливый билет!!!"}')
        else:
            print(f'Результат Задачи 7: {"Обычный билет"}')
    elif (menu == 8):
        # Задача 8
        vale = input("Введите кол-во программистов: ")
        end = int(vale[-1])
        butch = True
        if (len(vale) > 1):
            preend = int(vale[-2])
            if (preend == 1):
                print(f'Результат Задачи 8: {vale} программистов')
                butch = False
        if (end == 1 and butch == True):
            print(f'Результат Задачи 8: {vale} программист')
        elif (end >= 2 and end <= 4 and butch == True):
            print(f'Результат Задачи 8: {vale} программиста')
        elif (end == 0 or end >= 5 and butch == True):
            print(f'Результат Задачи 8: {vale} программистов')
        elif (butch == True):
            print(f'Результат Задачи 8: {"Ошибка ввода"}')
    elif (menu == 9):
        # Задача 9
        kvsummary = 0
        summary = 0
        frst = True
        while (summary != 0 or frst == True):
            frst = False
            znach = int(input("Введите число из списка: "))
            summary += znach
            kvsummary += znach**2
        print(f'Результат Задачи 9: {kvsummary}')     
    elif (menu == 10):
        lst = [1,2,3]
        itenr = iter(lst)
        pipi = 'aa', 'bb'
        print(itenr.__next__())
        print("ВЫХОД ИЗ ПРОГРАММЫ")
    else:
        print("Ошибка ввода меню")