# codewars 1

def summation(num):
    sum = 0
    for i in range(1, num + 1):
        sum += i
    return sum

# codewars 2

def count_sheeps(sheep):
    count = 0
    for i in range(len(sheep)):
        if sheep[i] == True:
            count +=1
        elif sheep[i] == False:
            count += 0
    return count

# codewars 3

def basic_op(operator, value1, value2):
    if operator == '+':
        return value1 + value2
    elif operator == '-':
        return value1 - value2
    elif operator == '*':
        return value1 * value2
    elif operator == '/':
        return value1 / value2

# codewars 4
def find_needle(haystack):
    return f'found the needle at position {haystack.index("needle")}'


