def func():
    goroda = {}

    stroka = input()
    while stroka != '':
        oblast, spisok = stroka.split(':')
        for gorod in spisok.split():
            goroda[gorod] = oblast
        stroka = input()

    for gorod in input().split():
        print(goroda[gorod])

func()