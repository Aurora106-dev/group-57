# codewars 1

def find_multiples(integer, limit):
    return list(range(integer, limit+1, integer))

# codewars 2

def count_by(x, n):
    arr = []
    for num in range(1, n+1):
        result = x * num
        arr.append(result)
    return arr
