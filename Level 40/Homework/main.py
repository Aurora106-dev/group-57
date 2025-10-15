# codewars 1
def no_space(x):
    str = ''
    for i in x:
        if i != ' ':
            str += i
    return str

# codewars 2

def litres(time):
    return time // 2

# codewars 3
def century(year):
    century = (year + 99) // 100
    return century

# codewars 4

def digitize(n):
    result = []
    new_n = str(n)[::-1]
    for i in str(new_n):
        result.append(int(i))
    return result

# codewars 5
def are_you_playing_banjo(name):
    if name[0] == "R" or name[0] == "r":
        return name + " plays banjo"
    else:
        return name + " does not play banjo"