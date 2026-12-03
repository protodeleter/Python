def exe1(lst: list):
    return sum(lst)

def exe2(lst: list):
    res = 1
    for i in lst:
        res *= i
    return res

def exe3(lst: list):
    return [max(lst), min(lst)]

def exe4(lst: list):
    for i in lst:
        print(i + "\r")

def exe4_1(lst: list, par: str):

    for i in lst:
        if i == par:
            return True
    return False


def exe5(lst: list):
    for i in lst:
        print(i + "\r")