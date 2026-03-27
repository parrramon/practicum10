def is_prime(number):
    if number <= 1:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


N = int(input('Введите натуральное число N: '))

prime_numbers = []

for num in range(1, N + 1):
    if is_prime(num):
        prime_numbers.append(str(num))

if prime_numbers:
    print(', '.join(prime_numbers))
else:
    print('В заданном диапазоне нет простых чисел')
