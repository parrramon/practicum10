def calculate_new_price(price, discount_card, holiday):
    total_discount = 0

    if price >= 30000:
        total_discount += 10
    elif price >= 20000:
        total_discount += 7
    elif price >= 15000:
        total_discount += 5
    elif price >= 5000:
        total_discount += 3

    if discount_card:
        total_discount += 5

    if holiday:
        total_discount += 3

    total_discount = min(total_discount, 15)

    new_price = round(price - (price*(total_discount / 100)), 2)

    return new_price


total_price = calculate_new_price(30000, True, False)
print(total_price)