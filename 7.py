def print_common_multiples(A, B, N):
    result = []

    for i in range(1, N + 1):
        if i % A == 0 and i % B == 0:
            result.append(str(i))

    if result:
        print(', '.join(result))
    else:
        print('Нет таких')


print_common_multiples(2, 4, 45)