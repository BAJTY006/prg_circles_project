def password_strenght(password, min_lenght = 8, require_digit = True):
    digit = False
    lenght = False
    correct = 0
    total = 1
    missing_rules = []
    if len(password) >= min_lenght:
        lenght = True
        correct += 1
    else:
        missing_rules.append("minimální délka")
    if require_digit == True:
        total += 1
        for i in password:
            if i.isdigit():
                digit = True
    if digit == True:
        correct += 1
    if require_digit == True and digit == False:
        missing_rules.append("Neobsahuje číslo")
    else:
        digit = True

    if lenght == True and digit == True:
        is_strong = True
    else:
        is_strong = False


    strong_percent = (correct / total) * 100
    return is_strong, strong_percent, missing_rules


position = password_strenght("abde1f")
print(position)

position_and_agument = password_strenght("asdfkj1sdf", require_digit=True)
print(position_and_agument)

symbol_off = password_strenght(require_digit=False, password="asdfsdfsdfsdfsdf")
