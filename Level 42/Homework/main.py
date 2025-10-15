# codewars 1

def calculator(string):
    [first, symb, second] = string.split(' ')
    if symb == '+':
        return '.' * (len(first) + len(second))
    elif symb == '*':
        return '.' * (len(first) * len(second))
    elif symb == '-':
        return '.' * (len(first) - len(second))
    else:
        return '.' * int(len(first) / len(second))
    
# codewars 2

def disemvowel(s):
    for i in "aeiouAEIOU":
        s = s.replace(i,'')
    return s

# codewars 3

def solution(text, ending):
    if text[-len(ending):] == ending:
        return True
    return False
# codewars 4
def bool_to_word(boolean):
    if boolean == True:
        return "Yes"
    else:
        return "No"
# codewars 5
def find_smallest_int(arr):
    return min(arr)