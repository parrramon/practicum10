def seconds_since_new_year(datetime_str):
    parts = datetime_str.split(' ')
    date_part = parts[0]
    time_part = parts[1]

    date_elements = date_part.split('/')
    time_elements = time_part.split(':')

    month = int(date_elements[0])
    day = int(date_elements[1])
    year = int(date_elements[2])
    hour = int(time_elements[0])
    minute = int(time_elements[1])
    second = int(time_elements[2])

    if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
        days_in_month = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    else:
        days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    total_days = 0
    for m in range(1, month):
        total_days += days_in_month[m]
    total_days += day - 1

    total_seconds = total_days * 24 * 3600 + hour * 3600 + minute * 60 + second

    return total_seconds


print(seconds_since_new_year('01/01/2025 00:02:58'))