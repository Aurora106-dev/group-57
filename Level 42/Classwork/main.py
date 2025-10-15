# codewars 1

def replace_exclamation(st):
    vowels = "aeiouAEIOU"
    result = ''
    for char in st:
        if char in vowels:
            result += '!'
        else:
            result += char
    return result

# codewars 2

def derive(coefficient, exponent): 
    return f'{coefficient * exponent}x^{exponent - 1}'

# codewars 3
WEEKDAY = {
    1: 'Sunday',
    2: 'Monday',
    3: 'Tuesday',
    4: 'Wednesday',
    5: 'Thursday',
    6: 'Friday',
    7: 'Saturday' }
ERROR = 'Wrong, please enter a number between 1 and 7'


def whatday(n):
    return WEEKDAY.get(n, ERROR)

# codewars 4

def get_size(w,h,d):
    area = 2*((d*w)+(h*d)+(h*w))
    volume = w*h*d
    lst = []
    lst.append(area)
    lst.append(volume)
    return lst