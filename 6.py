def check_sms(sms):
    if len(sms) <= 160:
        return sms

    else:
        return sms[:160]


result = check_sms('Привет, как дела?')
print(result)