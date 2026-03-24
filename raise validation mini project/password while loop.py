try:
    correct_pin = 1234
    attempts = 3
    while attempts >0:
        pin = int(input("enter pin:"))
        if pin == correct_pin:
            print("access granted")
        else:
            attempts -= 1
            print("wrong pin . attempts left:",attempts)
    if attempts == 0:
        raise Exception("card blocked")
except ValueError as e:
    print("error:",e)
