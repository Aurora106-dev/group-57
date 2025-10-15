# codewars 1
def repeat_str(repeat, string):
    return string*repeat

# codewars 2
def remove_char(s):
    return s[1 : -1]

# codewars 3
def sum_array(a):
    res = 0
    for i in a:
        res += i
    return res

# codewars 4
def square_sum(numbers):
    res = 0
    for num in numbers:
           res = res + num*num
    return res

# codewars 5
def positive_sum(arr):
    sum = 0
    for e in arr:
        if e > 0:
            sum = sum + e
    return sum