# codewars 1

def disemvowel(s):
    for i in "aeiouAEIOU":
        s = s.replace(i,'')
    return s

# codewars 2

def no_space(x):
    str = ''
    for i in x:
        if i != ' ':
            str += i
    return str

# codewars 3

def reverse(st):
    return " ".join(reversed(st.split())).strip()

# codewars 4
def addlength(str):
    result = []
    for word in str.split():
        result.append(f"{word} {len(word)}")
    return result

# codewars 5
def move_zeros(lst):
    last_non_zero_index = 0

    for i in range(len(lst)):
        if lst[i] != 0:
            lst[last_non_zero_index] = lst[i]
            last_non_zero_index += 1
    
    for i in range(last_non_zero_index, len(lst)):
        lst[i] = 0

    return lst