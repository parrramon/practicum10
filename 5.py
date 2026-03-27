def buy_phone_card():
    card = int(input('Введите стоимость карты (5, 10, 25, 50, 100) '))

    if card == 5 or card == 10:
        return card
    elif card == 25:
        return card + 3
    elif card == 50:
        return card + 8
    elif card == 100:
        return card + 20
    else:
        return 'Нет такого номинала'

result = buy_phone_card()
print('Ваш баланс:', result)