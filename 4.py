def make_payment(p):
    if 20 <= p <= 1000:
        print('Успех')
    else:
        print('Повторите попытку')


make_payment(100)