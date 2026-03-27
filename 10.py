def print_special_numbers(A, B):
    if A > B:
        A, B = B, A

    allowed_digits = {'1', '3', '4', '8', '9'}
    result = []

    for num in range(A, B + 1):
        if set(str(num)).issubset(allowed_digits):
            result.append(str(num))

    if result:
        print(', '.join(result))
    else:
        print('Нет подходящих')


print_special_numbers(10, 45)