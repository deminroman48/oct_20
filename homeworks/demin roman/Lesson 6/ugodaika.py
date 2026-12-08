import random
num = random.randint(1, 100)
print('Добро пожаловать в числовую угадайку')
def is_valid(num):
    num = num.strip()
    return num.isdigit() and 1 <= int(num) <= 100
attempts = 0
print('Программа загадала число в диапазоне от 1 до 100. Попытайся угадать какое это число')
while True:
    
    n = input('Введи число от 1 до 100: ')
    
    if is_valid(n) == False:
        print('А может быть все-таки введем целое число от 1 до 100?')
        continue
    attempts += 1
    n = int(n)
    if n < num:
        print('Ваше число меньше загаданного, попробуйте еще разок')
    elif n > num:
        print('Ваше число больше загаданного, попробуйте еще разок')
    else:
            print(f'Вы угадали с {attempts}-й попытки, поздравляем!')
            break
print('Спасибо, что играли в числовую угадайку. Еще увидимся...')  