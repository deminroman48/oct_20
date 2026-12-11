import random
digits = '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = '!#$%&*+-=?@^_.'
chars = ''
while True:
    try:
        total_pw = int(input('Какое количество паролей нужно сгенерировать? : '))
        if total_pw > 0:
            break
    except ValueError:
        pass
    print('Введите целое число больше нуля.')

while True:
    try:
        len_pw = int(input('Укажи длину одного пароля: '))
        if len_pw > 0:
            break
    except ValueError:
        pass
    print('Введите целое число больше нуля.')
digOn = input('Включать ли цифры 0123456789? (y/n)')
ABCon = input('Включать ли прописные буквы ABCDEFGHIJKLMNOPQRSTUVWXYZ? (y/n)')
abcOn = input('Включать ли строчные буквы abcdefghijklmnopqrstuvwxyz? (y/n)')
chOn = input('Включать ли символы !#$%&*+-=?@^_? (y/n)')
excOn = input('Исключать ли неоднозначные символы il1Lo0O? (y/n)')
if digOn == 'y':
    chars += digits
if ABCon == 'y':
    chars += uppercase_letters
if abcOn == 'y':
    chars += lowercase_letters
if chOn == 'y':
    chars += punctuation
if excOn == 'y':
    for c in 'il1Lo0O':
        chars = chars.replace(c,'')
        
def generate_password(count, length, chars):
    lst_pw = []
    for i in range(count):
        password = ''
        for i in range(length):
            password += random.choice(chars)
        lst_pw.append(password)
    return lst_pw
if not chars:
    print('Не выбран ни один набор символов!')
else:
    print(*generate_password(total_pw, len_pw, chars), sep='\n')                              
