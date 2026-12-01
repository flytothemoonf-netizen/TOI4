import math
def prime_generator():
    num = 2  # Начинаем проверку с двойки

    while True:
        is_prime = True  # число простое
        limit = int(math.sqrt(num)) + 1

        for i in range(2, limit):
            if num % i == 0:  # Если делится без остатка
                is_prime = False
                break
        if is_prime:
            yield num
        num += 1  # Переходим к следующему числу
gen = prime_generator()
for _ in range(10):
    print(next(gen))