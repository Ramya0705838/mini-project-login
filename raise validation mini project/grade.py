try:
    mark = int(input("enter mark:"))
    if mark < 0 or mark > 100:
        raise Exception("invalid mark range")
    if mark >=90:
        print("grade: a")
    elif mark >= 75:
        print("grade:b")
    elif mark >= 50:
        print("grad:c")
    else:
        print("fail")
except ValueError:
    print("invalid input")