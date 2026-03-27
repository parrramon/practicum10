def convert_datetime(datetime_str):
    parts = datetime_str.split(' ')

    if len(parts) != 2:
        print('Неверный формат. Ожидается "MM/DD/YYYY HR:MIN:SEC"')
        return

    date_part = parts[0]
    time_part = parts[1]

    date_elements = date_part.split('/')
    if len(date_elements) != 3:
        print('Неверный формат даты. Ожидается "MM/DD/YYYY"')
        return

    time_elements = time_part.split(':')
    if len(time_elements) != 3:
        print('Неверный формат времени. Ожидается "HR:MIN:SEC"')
        return

    try:
        month = int(date_elements[0])
        day = int(date_elements[1])
        year = int(date_elements[2])
        hour = int(time_elements[0])
        minute = int(time_elements[1])
        second = int(time_elements[2])
    except ValueError:
        print('Дата и время должны состоять из чисел')
        return

    if month < 1 or month > 12:
        print('Месяц должен быть от 1 до 12')
        return

    days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
        days_in_month[2] = 29

    if day < 1 or day > days_in_month[month]:
        print(f"В {month}-м месяце нет {day} дней.")
        return

    if hour < 0 or hour > 23:
        print('Час должен быть от 0 до 23')
        return

    if minute < 0 or minute > 59:
        print('Минуты должны быть от 0 до 59')
        return

    if second < 0 or second > 59:
        print('Секунды должны быть от 0 до 59')
        return

    yy = str(year)[-2:]

    if hour == 0:
        hour_12 = 12
        period = "AM"
    elif hour < 12:
        hour_12 = hour
        period = "AM"
    elif hour == 12:
        hour_12 = 12
        period = "PM"
    else:
        hour_12 = hour - 12
        period = "PM"

    print(f"{day:02d}.{month:02d}.{yy} {hour_12}:{minute:02d}:{second:02d} {period}")


convert_datetime('02/28/2008 09:45:10')