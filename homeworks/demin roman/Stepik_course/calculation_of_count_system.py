def to_base(n, base):
    if base < 2 or base > 36:
        raise ValueError("Основание должно быть от 2 до 36")
    if n == 0:
        return "0"
    if n < 0:
        return "-" + to_base(-n, base)

    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    while n > 0:
        result = digits[n % base] + result   # остаток — очередная цифра
        n //= base                           # отбрасываем последнюю цифру

    return result
num = int(input('Какое число нужно перевести: '))
o = int(input('Основние новой системы: '))
print(to_base(num, o))


